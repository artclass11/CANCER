from cancer_atlas.sources import _normalise_trial, _safe_limit


def test_safe_limit_is_bounded():
    assert _safe_limit(-5) == 1
    assert _safe_limit(12) == 12
    assert _safe_limit(500) == 50


def test_trial_normalisation_preserves_source_identity():
    study = {
        "protocolSection": {
            "identificationModule": {
                "nctId": "NCT01234567",
                "briefTitle": "A study in cancer research",
            },
            "statusModule": {
                "overallStatus": "RECRUITING",
                "lastUpdateSubmitDate": "2026-11-30",
            },
            "designModule": {"studyType": "INTERVENTIONAL", "phases": ["PHASE2"]},
            "conditionsModule": {"conditions": ["Lung Cancer"]},
            "sponsorCollaboratorsModule": {"leadSponsor": {"name": "Example University"}},
        }
    }
    result = _normalise_trial(study)
    assert result["id"] == "NCT01234567"
    assert result["status"] == "RECRUITING"
    assert result["conditions"] == ["Lung Cancer"]
    assert result["url"] == "https://clinicaltrials.gov/study/NCT01234567"
