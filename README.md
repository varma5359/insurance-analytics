# Insurance analytics

A Streamlit dashboard for exploring health insurance claims, policy, hospital,
customer, premium, rejection, settlement, and renewal analytics.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Data

The repository intentionally does not include datasets or generated reports.
Provide your own files under `data/processed/` and `reports/` before running the
analytics pages. Treat insurance and customer records as sensitive; keep them
out of source control and use only data you are authorized to process.