# CANCER Research Atlas

An evidence-first research discovery platform connecting cancer biology, published studies and clinical-trial records.

<p align="center">
<a href="https://github.com/artclass11/CANCER/archive/refs/heads/main.zip"><img alt="Download Source ZIP" src="https://img.shields.io/badge/Download-Source%20ZIP-1F6FEB?style=for-the-badge"></a>
<a href="https://github.com/artclass11/CANCER#quick-start"><img alt="Open Quick Start & API" src="https://img.shields.io/badge/Open-Quick%20Start%20%26%20API-0F766E?style=for-the-badge"></a>
<a href="https://github.com/artclass11/CANCER/tree/main/research"><img alt="Open Research Documentation" src="https://img.shields.io/badge/Open-Research%20Documentation-4B5563?style=for-the-badge"></a>
<a href="https://www.instagram.com/amormagics/"><img alt="Contact Instagram" src="https://img.shields.io/badge/Contact-Instagram-C13584?style=for-the-badge"></a>
</p>

**Status:** Early research tool only. It does not diagnose, prevent or treat cancer, provide patient-specific medical advice or recommend therapies.

The source ZIP contains project files, not a prebuilt installer. Local API addresses shown in the documentation become available only after the service is installed and started.

**Interested in acquiring, licensing or partnering on this project?** [Contact @amormagics on Instagram](https://www.instagram.com/amormagics/).

## Project documentation

<details>
<summary>Open full setup instructions, technical documentation and project details</summary>

# CANCER Research Atlas

**An open-source, evidence-first platform to accelerate cancer research and improve access to research information.**

> **Mission:** Help researchers connect cancer biology, published evidence, clinical trials and future therapeutic hypotheses so that more effective treatments can be discovered and rigorously tested.

**Important:** This project does not cure, diagnose, prevent, or treat cancer. It is an early research-discovery tool. It does not provide patient-specific medical advice, recommend therapies, determine trial eligibility, or replace an oncologist, pathologist, genetic counsellor, or clinical research team. No AI-generated hypothesis is a treatment.

## Why this project exists

Cancer is not one disease. It includes many diseases with different tissue origins, molecular drivers, immune environments, treatment responses and resistance mechanisms. A single universal cure is not currently available.

AI and modern computing can help researchers:
- Search and connect scientific publications and registered clinical trials.
- Organise evidence around cancer type, biomarker, molecular pathway, intervention and outcome.
- Explore public cancer datasets and reproducible analysis pipelines.
- Generate research questions that scientists can test experimentally.
- Improve clinical-trial discovery and research workflows.
- Make the quality, uncertainty and provenance of evidence visible.

The goal is not to automate medicine. The goal is to make good science easier to find, reproduce, challenge and extend.

## First release

The first version focuses on a usable research-discovery foundation:
1. Search published biomedical literature with PubMed.
2. Discover registered studies using the ClinicalTrials.gov API.
3. Preserve source identifiers, direct links and retrieval dates.
4. Maintain a historical research timeline and a daily evidence log.
5. Keep patient data out of the system by default.

## Quick start

Requirements: Python 3.11 or newer.

```bash
git clone https://github.com/artclass11/CANCER.git
cd CANCER
python -m venv .venv

# Linux / macOS
source .venv/bin/activate

# Windows PowerShell
# .venv\\Scripts\\Activate.ps1

python -m pip install --upgrade pip
pip install -e ".[dev]"
uvicorn cancer_atlas.main:app --reload
```

Open http://127.0.0.1:8000. API docs: http://127.0.0.1:8000/docs. Health check: http://127.0.0.1:8000/healthz.

Run tests with `pytest`.

## Daily research archive

GitHub Actions is designed to run a free, scheduled daily collection from public research indexes. It records newly indexed cancer publications and recently updated clinical-trial records as source-linked JSON/Markdown. A collector is not an evidence review: records must be critically appraised before anyone treats them as meaningful findings.

The historical overview begins with ancient records and proceeds through modern oncology. The daily feed focuses on new evidence and changes rather than rewriting the historical timeline.

## Technology

- Python 3.11+
- FastAPI + Pydantic
- HTTPX for bounded access to public research APIs
- Plain HTML, CSS and JavaScript for a lightweight accessible interface
- Pytest + GitHub Actions
- No paid API or hosted AI service required for the initial release

AI models may later be used as optional, replaceable research assistants. They must be grounded in traceable evidence and must not invent citations or turn hypotheses into clinical advice.

## Roadmap

### Foundation
- [x] Public repository and project safety scope
- [x] Historical timeline with verified source links
- [x] PubMed and ClinicalTrials.gov connectors (initial implementation)
- [x] Minimal responsive search interface
- [x] Daily GitHub Actions research collector (first scheduled run pending)
- [x] Automated tests and CI (execution evidence pending)

### Evidence and data
- [ ] Evidence records with source IDs, retrieval dates and version history
- [ ] Cancer type, histology, biomarker, gene and pathway vocabulary
- [ ] NCI Genomic Data Commons connector
- [ ] Dataset licence, consent, access-control and governance metadata
- [ ] Reproducible analysis notebooks and versioned public datasets

### Research intelligence
- [ ] Evidence graph linking papers, trials, biomarkers, targets and interventions
- [ ] Claim-level citations and uncertainty labels
- [ ] Resistance-mechanism and target-discovery workbench
- [ ] Reproducible, benchmarked computational drug-discovery experiments
- [ ] Optional local-model support with evaluation and audit logs

### Clinical translation — only with qualified partners
- [ ] Clinician-reviewed trial navigation
- [ ] Prospective validation and multi-site evaluation
- [ ] Privacy, security, bias and safety audits
- [ ] Regulatory assessment before any diagnostic or treatment-related deployment

## Non-negotiable safety principles

1. **No cure claims.** Never say that this software has cured cancer or that a proposed compound will cure a patient.
2. **No treatment instructions.** Do not prescribe, dose, stop, substitute or rank therapies for an individual.
3. **No automated diagnosis.** Do not interpret scans, pathology, symptoms or genomic results as a clinical diagnosis.
4. **No trial-eligibility decisions.** Public trial listings can be incomplete; only the study team can confirm eligibility.
5. **Evidence before model output.** Every scientific claim must link to its source, date and evidence type. Separate hypothesis from established evidence.
6. **Human oversight.** Clinical use requires qualified professionals and appropriate validation and regulatory review.
7. **Privacy by default.** Do not upload identifiable health information or patient records to this public MVP.
8. **Reproducibility.** Record dataset versions, code versions, analysis settings and model versions.
9. **Equity.** Evaluate performance across relevant populations and report under-represented data.
10. **Open science.** Prefer transparent methods, documented limitations and reusable code.

## Research data and source boundaries

- [ClinicalTrials.gov API](https://clinicaltrials.gov/data-api/about-api) — registered study records; registration is not proof that a treatment works.
- [PubMed / NCBI E-utilities](https://www.ncbi.nlm.nih.gov/books/NBK25501/) — biomedical literature index; an abstract is not a substitute for critical appraisal of the full study.
- [NCI Genomic Data Commons](https://gdc.cancer.gov/developers/gdc-application-programming-interface-api) — cancer genomic datasets; some data are controlled access and require appropriate authorisation.
- [NCI cancer research milestones](https://www.cancer.gov/research/progress/250-years-milestones) — historical overview of discoveries.
- [WHO Global Status Report on Cancer 2026](https://www.who.int/publications/i/item/9789240123977) — global cancer burden and cancer-control context.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md), [RESEARCH_ETHICS.md](RESEARCH_ETHICS.md) and [SECURITY.md](SECURITY.md). We welcome contributions from oncology clinicians, cancer biologists, bioinformaticians, data scientists, software engineers, statisticians, patients and advocates.

## Use the website (no technical setup)

The public website is designed for visitors who do not use GitHub or programming tools. After GitHub Pages is enabled, open:

**https://artclass11.github.io/CANCER/**

One-time repository setup by an owner:
1. Open the repository **Settings**.
2. Select **Pages** in the sidebar.
3. Under **Build and deployment**, set **Source** to **GitHub Actions**.
4. Save the setting. The next website deployment will publish the public site.

The repository is public, so the website and its content are public. Do not add private health information or patient records.

## Daily schedule

GitHub Actions runs the research collector every day at **06:00 UTC** (08:00 in Bucharest during standard time, 09:00 during summer time). It collects new PubMed records and recently updated ClinicalTrials.gov records, writes a dated research digest, and refreshes the website feed. The workflow can also be started manually from the repository's Actions tab. Scheduled runs can be delayed by GitHub; check the Actions run history for actual execution status.

The first publication of the website requires the one-time Pages setting above. Until then, daily research collection and repository archiving can continue independently.


</details>
