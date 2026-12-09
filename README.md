# CVE Risk Analysis Dashboard

Starter implementation for descriptive analysis of the CISA Known Exploited Vulnerabilities catalog. No predictive model or exploitation probability is claimed. KEV is a selected catalog, not a representative sample of all CVEs.

## Run locally
```bash
pip install streamlit pandas
streamlit run app.py
```
Download the official JSON from https://www.cisa.gov/known-exploited-vulnerabilities-catalog and upload it in the app. No network requests are made by the app. Results depend on the uploaded snapshot.

## Dashboard functionality

- Upload a CISA KEV JSON snapshot and validate required fields.
- Deduplicate CVE identifiers and filter by vendor.
- Inspect the number of unique catalog entries, top vendors and monthly catalog additions.
- Review the underlying filtered records.

## Interpretation

Vendor counts reflect the selected catalog, not comparative vendor security or exploitation rates. Monthly counts describe catalog additions, not dates of exploitation. Preserve the snapshot date when reporting findings.

## Validation checklist

Test a valid official snapshot, duplicate CVE identifiers, missing required fields, invalid dates and vendor filters. Screenshots and runtime validation remain pending.

## Snapshot data validation

A local CISA KEV snapshot dated 2026-11-30 was checked with pandas: 1,810 records, 1,810 unique CVE IDs and zero invalid addition dates. Top vendor counts: Microsoft 391, Cisco 104, Apple 96, Adobe 83, Google 77. This validates the input data and descriptive aggregation, not the Streamlit interface. Counts are not vendor risk rates.
