#!/usr/bin/env python3
"""Collect new cancer literature and recently updated trial records.

This is a metadata collector, not an evidence synthesis system. It deliberately
does not ask an AI model to interpret findings or recommend care.
"""

from __future__ import annotations

import json
import re
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import httpx

ROOT = Path(__file__).resolve().parents[1]
STATE_DIR = ROOT / "research" / "state"
DAILY_DIR = ROOT / "research" / "daily"
PUBMED_ESEARCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
PUBMED_ESUMMARY = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
CLINICAL_TRIALS = "https://clinicaltrials.gov/api/v2/studies"
USER_AGENT = "CANCER-Research-Atlas/0.1 (https://github.com/artclass11/CANCER)"
TIMEOUT = httpx.Timeout(30.0, connect=10.0)


def get_json(client: httpx.Client, url: str, params: dict[str, Any]) -> dict[str, Any]:
    last_error: Exception | None = None
    for attempt in range(3):
        try:
            response = client.get(url, params=params)
            response.raise_for_status()
            payload = response.json()
            if not isinstance(payload, dict):
                raise ValueError("Expected a JSON object")
            return payload
        except (httpx.HTTPError, ValueError) as exc:
            last_error = exc
            retryable = (
                isinstance(exc, (httpx.TimeoutException, httpx.NetworkError))
                or (
                    isinstance(exc, httpx.HTTPStatusError)
                    and (exc.response.status_code == 429 or exc.response.status_code >= 500)
                )
            )
            if not retryable or attempt == 2:
                break
            time.sleep(1.0 * (2**attempt))
    raise RuntimeError(f"Upstream research source failed: {last_error}") from last_error


def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        raise RuntimeError(f"State file is unreadable; refusing to overwrite: {path}")


def save_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    temporary.replace(path)


def fetch_pubmed(client: httpx.Client, start: date, end: date) -> tuple[list[dict[str, Any]], int]:
    search = get_json(
        client,
        PUBMED_ESEARCH,
        {
            "db": "pubmed",
            "term": "(neoplasms[MeSH Terms] OR cancer[Title/Abstract])",
            "datetype": "edat",
            "mindate": start.strftime("%Y/%m/%d"),
            "maxdate": end.strftime("%Y/%m/%d"),
            "retmode": "json",
            "retmax": 100,
            "sort": "date",
        },
    )
    result = search.get("esearchresult", {})
    ids = result.get("idlist", [])
    total = int(result.get("count", len(ids)) or 0)
    if not ids:
        return [], total

    summary = get_json(
        client,
        PUBMED_ESUMMARY,
        {"db": "pubmed", "id": ",".join(ids), "retmode": "json"},
    )
    summaries = summary.get("result", {})
    papers: list[dict[str, Any]] = []
    for pmid in summaries.get("uids", ids):
        item = summaries.get(pmid, {})
        if not isinstance(item, dict):
            continue
        article_ids = item.get("articleids", []) or []
        doi = next(
            (
                entry.get("value")
                for entry in article_ids
                if isinstance(entry, dict) and entry.get("idtype") == "doi"
            ),
            None,
        )
        authors = [
            author.get("name", "")
            for author in (item.get("authors", []) or [])[:6]
            if isinstance(author, dict) and author.get("name")
        ]
        papers.append(
            {
                "pmid": str(pmid),
                "title": item.get("title", "Title unavailable"),
                "journal": item.get("fulljournalname") or item.get("source"),
                "publication_date": item.get("pubdate"),
                "doi": doi,
                "authors": authors,
                "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
            }
        )
    return papers, total


def trial_last_update(status: dict[str, Any]) -> str | None:
    post_date = status.get("lastUpdatePostDateStruct") or {}
    return (
        post_date.get("date")
        or status.get("studyLastUpdateSubmitDate")
        or status.get("lastUpdateSubmitDate")
    )


def fetch_trials(
    client: httpx.Client, start: date, end: date
) -> tuple[list[dict[str, Any]], int]:
    date_range = f"AREA[LastUpdatePostDate]RANGE[{start.isoformat()},{end.isoformat()}]"
    payload = get_json(
        client,
        CLINICAL_TRIALS,
        {
            "query.cond": "cancer",
            "query.term": date_range,
            "pageSize": 100,
            "format": "json",
            "countTotal": "true",
            "sort": "LastUpdatePostDate:desc",
        },
    )
    total = int(payload.get("totalCount", 0) or 0)
    trials: list[dict[str, Any]] = []
    for study in payload.get("studies", []):
        protocol = study.get("protocolSection", {}) or {}
        ident = protocol.get("identificationModule", {}) or {}
        status = protocol.get("statusModule", {}) or {}
        design = protocol.get("designModule", {}) or {}
        conditions = protocol.get("conditionsModule", {}) or {}
        sponsor = protocol.get("sponsorCollaboratorsModule", {}) or {}
        nct_id = ident.get("nctId")
        if not nct_id:
            continue
        trials.append(
            {
                "nct_id": nct_id,
                "title": ident.get("briefTitle") or ident.get("officialTitle") or "Title unavailable",
                "status": status.get("overallStatus"),
                "study_type": design.get("studyType"),
                "phases": design.get("phases", []) or [],
                "conditions": conditions.get("conditions", []) or [],
                "last_update": trial_last_update(status),
                "sponsor": (sponsor.get("leadSponsor") or {}).get("name"),
                "url": f"https://clinicaltrials.gov/study/{nct_id}",
            }
        )
    return trials, total


def markdown_escape(value: Any) -> str:
    text = str(value or "Not reported")
    text = re.sub(r"\s+", " ", text).strip()
    return text.replace("|", r"\|")


def render_report(
    report_date: date,
    start: date,
    end: date,
    papers: list[dict[str, Any]],
    pubmed_total: int,
    trials: list[dict[str, Any]],
    trials_total: int,
    paper_truncated: bool,
    trials_truncated: bool,
) -> str:
    lines = [
        f"# Daily cancer research index — {report_date.isoformat()}",
        "",
        f"- Collection window: **{start.isoformat()} through {end.isoformat()}** (source indexing/update dates; not necessarily publication dates)",
        f"- Collected at: {datetime.now(timezone.utc).isoformat(timespec='seconds')}",
        "- Collection mode: automated metadata discovery; no automated efficacy assessment",
        "",
        "## Source coverage",
        "",
        f"- PubMed: {len(papers)} records collected out of {pubmed_total} matching records reported by the index"
        + (" (result cap reached; not exhaustive)." if paper_truncated else "."),
        f"- ClinicalTrials.gov: {len(trials)} updated study records collected out of {trials_total} matching records reported by the API"
        + (" (result cap reached; not exhaustive)." if trials_truncated else "."),
        "",
        "## Newly indexed publications",
        "",
    ]
    if papers:
        for paper in papers:
            authors = ", ".join(paper.get("authors", [])) or "Authors not listed"
            lines.extend(
                [
                    f"### [{markdown_escape(paper.get('title'))}]({paper['url']})",
                    f"- PMID: \`{paper['pmid']}\` | Journal: {markdown_escape(paper.get('journal'))}",
                    f"- Publication date shown by PubMed: {markdown_escape(paper.get('publication_date'))}",
                    f"- Authors: {markdown_escape(authors)}",
                    f"- DOI: {markdown_escape(paper.get('doi'))}",
                    "- Evidence note: bibliographic discovery only. Study design, results, limitations and clinical relevance require full-source review.",
                    "",
                ]
            )
    else:
        lines.extend(["No new PubMed records were returned in this collection window.", ""])

    lines.extend(["## Recently updated clinical-trial records", ""])
    if trials:
        for trial in trials:
            conditions = ", ".join(trial.get("conditions", [])[:5]) or "Conditions not listed"
            phases = ", ".join(trial.get("phases", [])) or "Phase not applicable or not reported"
            lines.extend(
                [
                    f"### [{markdown_escape(trial.get('title'))}]({trial['url']})",
                    f"- NCT ID: \`{trial['nct_id']}\` | Status: {markdown_escape(trial.get('status'))}",
                    f"- Last update: {markdown_escape(trial.get('last_update'))} | Type: {markdown_escape(trial.get('study_type'))} | Phase: {markdown_escape(phases)}",
                    f"- Conditions: {markdown_escape(conditions)}",
                    f"- Lead sponsor: {markdown_escape(trial.get('sponsor'))}",
                    "- Evidence note: registry metadata only. Registration, recruitment status and trial phase do not demonstrate safety or efficacy.",
                    "",
                ]
            )
    else:
        lines.extend(["No updated ClinicalTrials.gov records were returned in this collection window.", ""])

    lines.extend(
        [
            "## Interpretation boundary",
            "",
            "This feed is not a systematic review and does not rank treatments. PubMed indexing can lag publication, and the ClinicalTrials.gov search covers registry records matching the query and date filter, not every study worldwide. No record here constitutes a diagnosis, treatment recommendation, proof of benefit or trial-eligibility decision.",
            "",
            "## Next research step",
            "",
            "Select the highest-relevance records for human review. For each, inspect the full paper or complete registry record, establish study design and endpoints, assess bias and conflicts of interest, and identify independent validation or replication.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    today = datetime.now(timezone.utc).date()
    # A three-day overlap recovers from missed or delayed scheduled runs; the
    # state index prevents already-seen records from being reported twice.
    start = today - timedelta(days=3)
    end = today

    headers = {"User-Agent": USER_AGENT}
    with httpx.Client(timeout=TIMEOUT, headers=headers, follow_redirects=True) as client:
        papers, paper_total = fetch_pubmed(client, start, end)
        trials, trial_total = fetch_trials(client, start, end)

    known_pmids = set(load_json(STATE_DIR / "seen_pmids.json", []))
    known_trials = load_json(STATE_DIR / "seen_trials.json", {})
    new_papers = [paper for paper in papers if paper["pmid"] not in known_pmids]

    changed_trials: list[dict[str, Any]] = []
    for trial in trials:
        previous_update = known_trials.get(trial["nct_id"])
        if previous_update != trial.get("last_update"):
            changed_trials.append(trial)
        known_trials[trial["nct_id"]] = trial.get("last_update")

    all_pmids = sorted(known_pmids.union(paper["pmid"] for paper in papers))[-10000:]
    if len(known_trials) > 10000:
        known_trials = dict(list(sorted(known_trials.items()))[-10000:])

    report = render_report(
        today,
        start,
        end,
        new_papers,
        paper_total,
        changed_trials,
        trial_total,
        paper_total > len(papers),
        trial_total > len(trials),
    )
    DAILY_DIR.mkdir(parents=True, exist_ok=True)
    report_path = DAILY_DIR / f"{today.isoformat()}.md"
    report_path.write_text(report, encoding="utf-8")
    public_daily_dir = ROOT / "site" / "daily"
    public_daily_dir.mkdir(parents=True, exist_ok=True)
    (public_daily_dir / f"{today.isoformat()}.md").write_text(report, encoding="utf-8")

    # Publish a small, same-origin JSON feed for the public website. It contains
    # only public bibliographic and registry metadata, never patient data.
    latest_payload = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "report_date": today.isoformat(),
        "window_start": start.isoformat(),
        "window_end": end.isoformat(),
        "counts": {
            "pubmed_matching_records": paper_total,
            "new_publications_collected": len(new_papers),
            "clinicaltrials_matching_records": trial_total,
            "changed_trials_collected": len(changed_trials),
        },
        "publications": new_papers,
        "trials": changed_trials,
        "report_url": f"daily/{today.isoformat()}.md",
        "notice": (
            "Automated public-record discovery only. It does not assess efficacy, "
            "make treatment recommendations or determine trial eligibility."
        ),
    }
    save_json(ROOT / "site" / "data" / "latest.json", latest_payload)
    save_json(STATE_DIR / "seen_pmids.json", all_pmids)
    save_json(STATE_DIR / "seen_trials.json", known_trials)

    print(
        json.dumps(
            {
                "report": str(report_path.relative_to(ROOT)),
                "new_publications": len(new_papers),
                "changed_trials": len(changed_trials),
                "pubmed_matching_records": paper_total,
                "clinicaltrials_matching_records": trial_total,
                "window_start": start.isoformat(),
                "window_end": end.isoformat(),
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"Daily research collection failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
