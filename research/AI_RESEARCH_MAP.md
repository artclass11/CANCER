# AI and technology research map

**Last reviewed:** 2 December 2026  
**Purpose:** identify research areas where open, reproducible computing can accelerate scientific discovery. This document is a research agenda, not a clinical guideline.

## Core scientific problem

Cancer comprises many diseases. Tumours vary by tissue, cell lineage, mutations, epigenetic state, immune environment, microbiome, treatment history and evolutionary trajectory. Even cells inside one tumour can be heterogeneous. A useful research platform must therefore avoid a one-size-fits-all "cancer model."

The long-term objective is to help researchers move through a disciplined evidence-to-experiment loop:

1. Assemble high-quality and appropriately governed data.
2. Identify reproducible biological patterns and candidate mechanisms.
3. Generate hypotheses about targets, resistance and candidate interventions.
4. Test hypotheses in independent datasets and appropriate preclinical models.
5. Validate promising findings experimentally with qualified research teams.
6. Translate only adequately supported findings into ethically reviewed clinical studies.
7. Measure patient-relevant outcomes, harms, access and long-term durability.

AI can assist at each stage. It cannot replace biological experiments, clinical trials or medical judgement.

## Current high-value AI areas

### 1. Multimodal and multi-omics integration

Combine (where licensing and governance permit) DNA mutations, copy-number changes, RNA expression, epigenetics, protein abundance, spatial/single-cell measurements, digital pathology, radiology and clinical outcomes. This may help distinguish tumour subtypes, cell states, microenvironment patterns and mechanisms of resistance that are missed by a single data type.

**Research questions**
- Which molecular patterns reproduce in genuinely independent hospitals and populations?
- Does integrating modalities improve prediction beyond the strongest single modality?
- Which signals are causal mechanisms, and which are proxies for treatment, site or demographic variables?
- How robust are results when a data modality is missing or measured with a different platform?

A 2026 *Nature Reviews Cancer* review describes AI integration across multi-omics and clinical data as a key direction while highlighting the biological complexity that motivates it: [Liu et al., 21 April 2026](https://www.nature.com/articles/s41568-026-00922-2).

### 2. Computational pathology and imaging

Foundation models can learn representations from digitised tissue slides and medical images. Research opportunities include tumour subtyping, biomarker discovery, grading, spatial context and workflow support.

**Required checks:** external multi-site validation, differences in scanners and staining, pathology review, subgroup performance, false-negative and false-positive consequences, and proof that a tool improves a clinical workflow rather than only a benchmark score.

A 2026 review discusses the potential of pathology foundation models and the need for integration with clinical expertise: [Embaye et al., 4 September 2026](https://www.sciencedirect.com/science/article/pii/S3117347026001082).

### 3. Single-cell and spatial tumour biology

Bulk tumour measurements average across many cell types. Single-cell and spatial approaches can help investigate rare cell populations, immune-cell states, tumour evolution and resistance-associated niches.

A 21 April 2026 NCI report describes an NIH-funded study of scSurvival, a model using single-cell tumour data to predict survival patterns and identify cell populations associated with risk. Its reported analysis included clinical data from more than 150 patients; this is a research result, not evidence that model-directed treatment improves survival: [NCI report](https://www.cancer.gov/news-events/press-releases/2026/ai-predicts-cancer-survival).

### 4. Drug discovery and target prioritisation

AI can help rank candidate targets, predict molecular interactions, search chemical libraries, suggest repurposing hypotheses, design experiments and prioritise combinations for laboratory testing.

**Hard rule:** a computationally plausible molecule is not a medicine. Predictions must be checked for target validity, selectivity, toxicity, pharmacokinetics, resistance, reproducibility and appropriate experimental evidence. Cell-line activity is not proof of benefit in animals or people.

The platform should store each computational proposal as a versioned *hypothesis* linked to its input data, model, assumptions, uncertainty, negative results and required validation.

### 5. Resistance and tumour evolution

Treatment resistance can arise through pre-existing subclones, new mutations, lineage plasticity, pathway bypass, altered antigen presentation, immune suppression and microenvironment interactions. Longitudinal and single-cell data may help researchers study these processes.

Potential CANCER modules:
- evidence graph of resistance mechanisms;
- temporal tumour-evolution literature map;
- pathway and target dependency explorer;
- reproducible cross-cohort analyses;
- negative-result and replication tracker.

No model should infer an individual patient's resistance profile or recommend a treatment in this project.

### 6. Clinical-trial evidence and research navigation

AI can help classify trial records, summarise protocol design, compare endpoints and identify changes in study records. ClinicalTrials.gov listings do not prove safety or efficacy, and public search results cannot determine any person's eligibility.

The first version only indexes public metadata and links to the original records. Future patient-facing navigation would require clinical partners, privacy review and carefully validated governance.

### 7. Prevention and early detection

Technology may improve risk-factor research, screening workflows, image quality, pathology review and follow-up. Screening tools must be evaluated for the population and intended use, including harms from false positives, overdiagnosis and unequal access. Risk estimation is not diagnosis.

## Evidence maturity: keep the categories separate

A daily research report must label each finding as one of:

| Evidence class | What it can support | What it cannot establish alone |
|---|---|---|
| In-silico / computational | A testable hypothesis or ranking | Biological activity or patient benefit |
| Cell line / organoid | Activity in a defined model | Human efficacy or safety |
| Animal / preclinical | In-vivo biological and safety signals | Human benefit |
| Retrospective human data | Associations and candidate signals | Causality or prospective utility |
| Prospective observational study | Forward-collected human evidence | Randomised treatment effect |
| Early-phase trial | Preliminary safety, dose and activity signals | Confirmatory efficacy |
| Randomised controlled trial | Comparative effect in its studied setting | Universal benefit or applicability to everyone |
| Systematic review / meta-analysis | Synthesis of included evidence | Higher certainty than its underlying studies |
| Regulatory approval / guideline | A defined authorised or recommended use | Indication outside its label or population |

Clinical evidence must be assessed for study design, sample size, bias, endpoints, follow-up, effect size, uncertainty, conflicts of interest, external validation and replication. A model's accuracy statistic is not a patient outcome.

A 2026 review of 202 oncology AI publications describes an evidence gradient: some imaging and screening workflow applications have stronger clinical validation than many research-stage drug-discovery and treatment-selection applications. This is a reason to assess each use case separately, not to assume all oncology AI is clinically ready: [Kuchana et al., *Molecular Cancer*, 22 August 2026](https://link.springer.com/article/10.1186/s12943-026-02771-x).

## Recommended development sequence for CANCER

### Phase A — Trustworthy discovery infrastructure
- PubMed and ClinicalTrials.gov ingestion with source IDs and update dates.
- Historical timeline and source catalogue.
- Deduplication, source status, error reporting and reproducible daily archives.
- Search UI that links to original records.
- Automated tests and provenance checks.

### Phase B — Structured evidence graph
- Standardise cancer type, histology, gene, variant, pathway, biomarker, intervention and outcome terms.
- Link publications, trial records, public datasets and regulatory documents.
- Retain contradictory and negative findings.
- Track every assertion to the supporting source and the evidence class.

### Phase C — Reproducible computational research
- Use public, appropriately licensed datasets, including NCI Genomic Data Commons resources where permitted.
- Build baseline models before complex foundation models.
- Separate training, validation and external test cohorts at patient/site level to prevent leakage.
- Compare models to transparent statistical baselines.
- Record seeds, software versions, data versions, splits, metrics and failure cases.

### Phase D — Human-led validation
- Partner with cancer biologists, pathologists, oncologists, biostatisticians and patient advocates.
- Test computational hypotheses using appropriate independent experiments.
- Require replication before claiming a discovery.
- Conduct prospective clinical research only through qualified, ethically approved teams.

## Immediate research priorities

1. **Quality of data:** source provenance, missingness, measurement differences, population representation and dataset leakage.
2. **Tumour heterogeneity:** single-cell and spatial biology, treatment resistance and evolutionary trajectories.
3. **Multimodal validation:** test whether multi-omics plus pathology adds reproducible value beyond strong baselines.
4. **Drug-target validation:** require experimentally measurable hypotheses, not just model-generated rankings.
5. **Clinical translation:** focus on evidence quality, workflow value, patient-relevant endpoints and access equity.

## Source starting points

- [NCI milestones in cancer research](https://www.cancer.gov/research/progress/250-years-milestones)
- [NCI scSurvival research report (2026)](https://www.cancer.gov/news-events/press-releases/2026/ai-predicts-cancer-survival)
- [Nature Reviews Cancer multi-omics review (2026)](https://www.nature.com/articles/s41568-026-00922-2)
- [Molecular Cancer AI oncology evidence review (2026)](https://link.springer.com/article/10.1186/s12943-026-02771-x)
- [Pathology foundation model review (2026)](https://www.sciencedirect.com/science/article/pii/S3117347026001082)
- [NCI Genomic Data Commons API and data access](https://gdc.cancer.gov/developers/gdc-application-programming-interface-api)
- [WHO Global Status Report on Cancer 2026](https://www.who.int/publications/i/item/9789240123977)


## Recent concrete example: spatial mechanics plus molecular maps (December 2026)

The SAM-T study combines atomic-force-microscopy measurements of local tissue stiffness with histology, spatial transcriptomics and single-nucleus RNA sequencing from the same human tumour specimens. It reports associations between stiffer tumour regions and mechanosensitive malignant-cell programmes, with tumour- and cell-type-specific responses in stromal and immune compartments.

- **Source:** Luthria et al., *Cancer Research*, published 8 December 2026; [PMID 43152757](https://pubmed.ncbi.nlm.nih.gov/43152757/); [DOI 10.1158/0008-5472.CAN-25-1550](https://doi.org/10.1158/0008-5472.CAN-25-1550).
- **Research value:** illustrates how physical tissue measurements can be aligned with spatial and single-cell molecular states to investigate tumour ecosystems.
- **Evidence boundary:** human-tissue spatial associations do not prove that stiffness causes the observed cell states, and do not establish clinical benefit from mechanically targeted interventions.
- **Reproducibility priorities:** specimen provenance, spatial co-registration error, tissue handling, stiffness calibration, platform/batch effects, cell annotation, independent tumour-site replication and availability of raw data/code.

This is a research-method example, not a validated clinical biomarker or treatment-selection tool.

## Recent concrete example: locked multimodal AI analyses of randomized breast-cancer trials (December 2026)

At SABCS 2026, conference abstracts GS1-1 and GS1-2 reported analyses of Ataraxis Breast CTX, a model combining H&E whole-slide pathology images with clinical variables to estimate prognosis and chemotherapy benefit.

- **TAILORx analysis (GS1-1):** the model was locked before analysis and not retrained or recalibrated. The analysis included 6,735 participants with digitized slides and clinical data, including 4,515 with intermediate Oncotype DX scores. A treatment-by-model interaction for chemotherapy benefit was reported in this randomized subgroup (P=0.001). This is a retrospective reanalysis of a randomized trial dataset, not a prospective model-guided treatment study.
- **SWOG-8814 analysis (GS1-2):** blinded external validation used digitized slides from 677 of 1,477 participants in a randomized trial. The prognostic score showed a five-year time-dependent AUC of 0.70. The exploratory treatment-by-benefit interaction was suggestive but did not meet conventional statistical significance (P=0.053); the high-benefit subgroup estimate also had a confidence interval crossing no effect.
- **Source:** [SABCS General Session 1 abstracts, 9 December 2026](https://sabcs.org/events/2026/general-session-1-2/).
- **Conflict / provenance:** several authors are affiliated with Ataraxis AI, the model developer. Treat this as a material commercial interest and assess the complete disclosures.
- **Evidence boundary:** prognostic discrimination is not the same as predicting differential treatment benefit. Retrospective trial-dataset analyses do not demonstrate that AI-guided decisions improve outcomes, reduce toxicity or generalise to current populations. Slide availability in SWOG-8814 was incomplete, so selection and representativeness require scrutiny.
- **Reproducibility priorities:** obtain full abstract/poster and any peer-reviewed report; verify locked-model timing, patient-level split discipline, tissue availability, prespecified thresholds, calibration, treatment interaction estimates and confidence intervals. Require independent replication and prospective impact evaluation before any clinical-utility claim.

This is a research example only. CANCER must not use such models to recommend treatment or make individual patient decisions.

