# Contributing to CANCER Research Atlas

Thank you for helping improve open cancer research discovery.

## Good first contributions
- Improve the historical research timeline using reliable historical and scientific sources.
- Add a new public literature or clinical-trial data connector.
- Improve source provenance, identifiers and date handling.
- Add reproducible tests or documentation.
- Review data licensing, accessibility, privacy and bias risks.

## Contribution rules
1. Open an issue describing the problem, source and expected change.
2. Keep changes small, reproducible and source-backed.
3. Include tests for parsers, data transformations and API behaviour.
4. Never commit patient data, credentials, private datasets or unlicensed material.
5. Never add patient-specific diagnosis or treatment advice.
6. Mark preprints and non-peer-reviewed findings explicitly.
7. Do not report a model or drug as a cure based on computational evidence alone.

## Research record checklist
For each paper or trial, capture the DOI/PMID/NCT identifier, title, source URL, publication/update date, cancer type, study design, cohort/model, intervention or exposure, outcomes, limitations and validation status.

## Local development

\`\`\`bash
python -m pip install -e ".[dev]"
pytest
uvicorn cancer_atlas.main:app --reload
\`\`\`

All external research-source access must have timeouts, bounded retries, rate-limit awareness and clear errors.
