# CVE Risk Analysis Dashboard

Starter implementation for descriptive analysis of the CISA Known Exploited Vulnerabilities catalog. No predictive model or exploitation probability is claimed. KEV is a selected catalog, not a representative sample of all CVEs.

## Run locally
```bash
pip install streamlit pandas
streamlit run app.py
```
Download the official JSON from https://www.cisa.gov/known-exploited-vulnerabilities-catalog and upload it in the app. No network requests are made by the app. Results depend on the uploaded snapshot.
