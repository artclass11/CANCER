"""Small, auditable clients for public cancer-research indexes.

No patient information is sent to these services. Only user-entered search terms
are forwarded. Returned records retain source identifiers and canonical links.
"""

from __future__ import annotations

import asyncio
from typing import Any

import httpx

PUBMED_ESEARCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
PUBMED_ESUMMARY = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
CLINICAL_TRIALS = "https://clinicaltrials.gov/api/v2/studies"
USER_AGENT = "CANCER-Research-Atlas/0.1 (open-source research discovery)"
TIMEOUT = httpx.Timeout(20.0, connect=8.0)


class ResearchSourceError(RuntimeError):
    """Raised when a public research source cannot be queried safely."""


async def _get_json(
    client: httpx.AsyncClient, url: str, params: dict[str, Any]
) -> dict[str, Any]:
    """Fetch JSON with bounded retries for transient upstream failures."""
    last_error: Exception | None = None
    for attempt in range(3):
        try:
            response = await client.get(url, params=params)
            response.raise_for_status()
            payload = response.json()
            if not isinstance(payload, dict):
                raise ValueError("Unexpected JSON response shape")
            return payload
        except (httpx.HTTPError, ValueError) as exc:
            last_error = exc
            retryable = (
                isinstance(exc, httpx.TimeoutException)
                or isinstance(exc, httpx.NetworkError)
                or (
                    isinstance(exc, httpx.HTTPStatusError)
                    and (exc.response.status_code == 429 or exc.response.status_code >= 500)
                )
            )
            if not retryable or attempt == 2:
                break
            await asyncio.sleep(0.5 * (2**attempt))
    raise ResearchSourceError(f"Research source request failed: {last_error}") from last_error


def _safe_limit(limit: int, maximum: int = 50) -> int:
    return max(1, min(int(limit), maximum))


async def search_pubmed(query: str, limit: int = 20) -> list[dict[str, Any]]:
    """Search PubMed and return citation metadata (not full-text content)."""
    query = query.strip()[:200]
    if not query:
        query = "cancer"
    term = f"({query}) AND (neoplasms[MeSH Terms] OR cancer[Title/Abstract])"

    headers = {"User-Agent": USER_AGENT}
    async with httpx.AsyncClient(timeout=TIMEOUT, headers=headers, follow_redirects=True) as client:
        search = await _get_json(
            client,
            PUBMED_ESEARCH,
            {
                "db": "pubmed",
                "term": term,
                "retmode": "json",
                "retmax": _safe_limit(limit),
                "sort": "date",
            },
        )
        id_list = search.get("esearchresult", {}).get("idlist", [])
        if not id_list:
            return []

        summary = await _get_json(
            client,
            PUBMED_ESUMMARY,
            {"db": "pubmed", "id": ",".join(id_list), "retmode": "json"},
        )

    records = summary.get("result", {})
    results: list[dict[str, Any]] = []
    for pmid in records.get("uids", id_list):
        item = records.get(pmid, {})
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
            for author in (item.get("authors", []) or [])[:5]
            if isinstance(author, dict) and author.get("name")
        ]
        results.append(
            {
                "id": str(pmid),
                "title": item.get("title", "Title unavailable"),
                "journal": item.get("fulljournalname") or item.get("source"),
                "publication_date": item.get("pubdate"),
                "doi": doi,
                "authors": authors,
                "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
                "source": "PubMed",
            }
        )
    return results


def _normalise_trial(study: dict[str, Any]) -> dict[str, Any]:
    protocol = study.get("protocolSection", {}) or {}
    identification = protocol.get("identificationModule", {}) or {}
    status = protocol.get("statusModule", {}) or {}
    design = protocol.get("designModule", {}) or {}
    conditions = protocol.get("conditionsModule", {}) or {}
    sponsor = protocol.get("sponsorCollaboratorsModule", {}) or {}
    nct_id = identification.get("nctId")
    return {
        "id": nct_id,
        "title": identification.get("briefTitle") or identification.get("officialTitle"),
        "status": status.get("overallStatus"),
        "study_type": design.get("studyType"),
        "phases": design.get("phases", []) or [],
        "conditions": conditions.get("conditions", []) or [],
        "last_update": (status.get("lastUpdatePostDateStruct") or {}).get("date")
        or status.get("studyLastUpdateSubmitDate")
        or status.get("lastUpdateSubmitDate"),
        "lead_sponsor": (sponsor.get("leadSponsor") or {}).get("name"),
        "url": f"https://clinicaltrials.gov/study/{nct_id}" if nct_id else "https://clinicaltrials.gov/",
        "source": "ClinicalTrials.gov",
    }


async def search_trials(query: str, limit: int = 20) -> list[dict[str, Any]]:
    """Search public ClinicalTrials.gov study records.

    A listing is not evidence that an intervention works and is not an
    eligibility determination.
    """
    query = query.strip()[:200] or "cancer"
    headers = {"User-Agent": USER_AGENT}
    async with httpx.AsyncClient(timeout=TIMEOUT, headers=headers, follow_redirects=True) as client:
        payload = await _get_json(
            client,
            CLINICAL_TRIALS,
            {
                "query.cond": query,
                "pageSize": _safe_limit(limit),
                "format": "json",
            },
        )
    return [
        _normalise_trial(item)
        for item in payload.get("studies", [])
        if isinstance(item, dict)
    ]
