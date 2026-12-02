# Daily research collector

The GitHub Actions workflow runs every day at 06:00 UTC (08:00 in Bucharest during standard time) and can also be started manually from the Actions tab.

It queries:
- PubMed/NCBI E-utilities for cancer records recently added to the index.
- ClinicalTrials.gov API v2 for cancer studies with recent registry updates.

The report and deduplication state are stored in:
- \`research/daily/YYYY-MM-DD.md\`
- \`research/state/seen_pmids.json\`
- \`research/state/seen_trials.json\`

The collection window overlaps by three days to recover from delayed or missed runs. Seen PMIDs and trial update dates prevent repeat entries. API failures fail the job rather than publishing a misleading "no findings" report.

This is metadata ingestion, not a systematic review, efficacy ranking or treatment recommendation. A human research review is required before interpreting findings.
