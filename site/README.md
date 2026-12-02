# Public website

This folder is the non-technical public website published with GitHub Pages.

The homepage contains guided search links to PubMed and ClinicalTrials.gov. Search terms are sent to those source websites when a visitor chooses a search button; this website does not collect accounts or patient information.

The daily GitHub Actions collector writes a source-linked update to `data/latest.json` and a dated digest to `daily/YYYY-MM-DD.md`. The website refreshes its visible update list from that same-origin JSON file.

Before first publication, enable GitHub Pages for this repository and select **GitHub Actions** as the publishing source in Settings → Pages.
