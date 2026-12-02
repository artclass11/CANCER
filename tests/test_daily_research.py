from datetime import date

from scripts.daily_research import markdown_escape, render_report, trial_last_update


def test_trial_last_update_prefers_last_posted_update_not_first_posting():
    status = {
        "studyFirstPostDateStruct": {"date": "2024-01-01"},
        "lastUpdatePostDateStruct": {"date": "2026-11-30"},
        "studyLastUpdateSubmitDate": "2026-11-29",
    }
    assert trial_last_update(status) == "2026-11-30"


def test_markdown_escape_keeps_external_values_as_plain_text():
    assert markdown_escape("Lung | breast cancer") == r"Lung \| breast cancer"


def test_report_labels_collection_as_metadata_not_efficacy_assessment():
    paper = {
        "pmid": "12345",
        "title": "Cancer research update",
        "journal": "Example Journal",
        "publication_date": "2026 Dec",
        "doi": "10.example/123",
        "authors": ["A. Author"],
        "url": "https://pubmed.ncbi.nlm.nih.gov/12345/",
    }
    report = render_report(
        report_date=date(2026, 12, 2),
        start=date(2026, 11, 29),
        end=date(2026, 12, 2),
        papers=[paper],
        pubmed_total=1,
        trials=[],
        trials_total=0,
        paper_truncated=False,
        trials_truncated=False,
    )
    assert "bibliographic discovery only" in report
    assert "not a systematic review" in report
    assert "12345" in report
