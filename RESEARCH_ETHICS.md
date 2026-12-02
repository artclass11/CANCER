# Research ethics, privacy and scientific integrity

CANCER Research Atlas is a public research-discovery project. It is not a clinical service.

## Patient safety
- Never provide an individual diagnosis, prognosis, treatment choice, dosing instruction or trial-eligibility decision.
- Never ask users to upload identifiable patient records, scans, pathology slides, genomic files or medical documents to the public MVP.
- Public trial listings do not establish efficacy, safety or eligibility. Refer personal questions to the treating oncology team and the study site's official contact.
- Never delay or replace evidence-based care with experimental hypotheses or AI outputs.

## Evidence standards
Every material claim must include a stable identifier or direct source URL, publication or update date, study design, population/model, cancer type, results and limitations. Distinguish:
- cell-line and organoid experiments;
- animal/preclinical studies;
- retrospective observational studies;
- prospective observational studies;
- early-phase clinical trials;
- randomised controlled trials;
- systematic reviews and meta-analyses;
- regulatory approvals and clinical guidelines.

Do not combine evidence categories into a single "confidence score" without a documented, validated methodology. Statistical significance is not the same as clinical importance. Association is not causation. Model accuracy is not proof of patient benefit.

## AI governance
- AI outputs are research hypotheses, not medical recommendations.
- Preserve source links and quoted/derived claim provenance.
- Label generated summaries and record model/version, prompt/template and review status.
- Check every citation against the original source; models can fabricate citations and misstate findings.
- Report uncertainty, negative findings, conflicts of interest, dataset shift, subgroup performance and failed replications.
- Never train, fine-tune or evaluate on identifiable clinical data without appropriate legal basis, consent/ethics approval and data governance.

## Data governance
- Collect public bibliographic metadata only in the initial release.
- Respect source terms, rate limits, licences and attribution requirements.
- Do not download controlled-access genomic or clinical data without authorisation.
- Maintain data provenance, timestamps, version history and deletion procedures.
- Do not put credentials, API tokens, patient data or private records in Git history, issues or logs.

## Clinical deployment gate
Any feature intended to diagnose, screen, predict an individual patient's outcome, triage, recommend therapy or influence care needs qualified clinical partners, a defined intended use, prospective external validation, fairness and safety evaluation, privacy/security review, regulatory assessment and appropriate quality management before deployment.
