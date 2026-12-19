# Insurance Claims & Business Performance Analytics Platform

A function-based Python and Streamlit project for analyzing health-insurance claims, policy portfolios, hospitals, customers, premium collections, rejections, settlement turnaround, renewals, and rule-based claim-review indicators.

The project demonstrates an end-to-end CSV analytics workflow: ingest and validate source data, clean and preprocess records, integrate related datasets, generate business reports, and explore the results through a Streamlit dashboard.

> **Data privacy:** Use synthetic, anonymized, or otherwise authorized data only. Do not commit real customer, policy, payment, or medical/claim records to this repository.

---

## Table of contents

- [Project objectives](#project-objectives)
- [Technology stack](#technology-stack)
- [Architecture and workflow](#architecture-and-workflow)
- [Repository structure](#repository-structure)
- [Source datasets](#source-datasets)
- [Setup on Windows](#setup-on-windows)
- [Run the data pipelines](#run-the-data-pipelines)
- [Run the Streamlit dashboard](#run-the-streamlit-dashboard)
- [Dashboard pages](#dashboard-pages)
- [Generated outputs](#generated-outputs)
- [Business rules and metric interpretation](#business-rules-and-metric-interpretation)
- [Weekly data refresh workflow](#weekly-data-refresh-workflow)
- [Troubleshooting](#troubleshooting)
- [Current scope and limitations](#current-scope-and-limitations)
- [Possible future enhancements](#possible-future-enhancements)

## Project objectives

The platform is designed to answer questions such as:

- Which hospitals and treatments account for the highest claim amounts?
- How many claims are received, and how do claim amounts change over time?
- Which regions have higher claim rejection rates?
- Which age groups account for more claims?
- What are the common reasons for claim rejection?
- How long do settled claims take to settle?
- How much premium has been recorded as successfully collected?
- What is the distribution of policy renewal statuses?
- Which claims meet simple rules that warrant further review?

The suspicious-claim feature is a **rule-based review aid**, not a fraud-detection model. A flagged record is not proof of fraud.

## Technology stack

| Area | Technologies |
|---|---|
| Programming language | Python |
| Data manipulation | Pandas, NumPy |
| Visualization libraries | Matplotlib, Seaborn |
| Interactive dashboard | Streamlit |
| Input and intermediate storage | CSV files |
| File and path handling | Python standard library |

The current implementation does not require a database, Power BI, Excel, scikit-learn, machine learning, or deep learning.

## Architecture and workflow

The project is organized into five functional modules.

### Module 1 — Data ingestion and validation

- Reads source CSV files.
- Checks required columns against configured dataset schemas.
- Identifies missing values and duplicate records.
- Checks selected business rules, such as non-negative claim and premium amounts and valid customer age ranges.
- Reports data-quality issues without silently modifying the original source file.

### Module 2 — Data cleaning and preprocessing

- Standardizes text, numeric values, dates, and identifiers.
- Handles missing mandatory values according to configured rules.
- Identifies duplicate primary-key records.
- Separates rejected records from accepted records.
- Creates derived date and business features where configured.
- Writes cleaned datasets to data/processed/ and rejected records to data/rejected/.

### Module 3 — Data integration

Combines the cleaned datasets into two analytical master datasets:

- integrated_claims.csv: one record per claim, enriched with customer, policy, hospital, treatment, and latest available claim-status information.
- integrated_policies.csv: one record per policy, enriched with customer details and summarized premium-payment and renewal information.

The integration process uses left joins to preserve base claim and policy records. One-to-many status, payment, and renewal histories are summarized before joining to avoid unintentionally multiplying claim or policy rows.

### Module 4 — Business analytics and reporting

Generates separate CSV reports for hospital, treatment, regional, customer, rejection, settlement, financial, renewal, monthly trend, and suspicious-claim analysis.

### Module 5 — Streamlit dashboard

Provides a browser-based interface for exploring integrated datasets and generated reports. The Admin Upload page currently supports CSV preview and basic required-column validation; it does not yet persist uploads or run the processing pipelines.

### End-to-end flow

~~~text
Eight source CSV datasets
          |
          v
Module 1: Ingestion & validation
          |
          v
Module 2: Cleaning & preprocessing
          |
          +------> Rejected records
          |
          v
Eight cleaned CSV datasets
          |
          v
Module 3: Data integration
          |
          +------> integrated_claims.csv
          |
          +------> integrated_policies.csv
          |
          v
Module 4: Business analytics
          |
          v
Ten analytical CSV reports
          |
          v
Module 5: Streamlit dashboard
          |
          v
Business users explore KPIs,
charts, summaries, and records
~~~

## Repository structure

The repository contains Python source code and the dashboard. Runtime datasets and generated reports are intentionally excluded from source control.

~~~text
insurance-analytics/
|
|-- app.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|
|-- .streamlit/
|   |-- config.toml
|
|-- admin/
|   |-- __init__.py
|   |-- upload.py
|
|-- config/
|   |-- __init__.py
|   |-- business_rules.py
|   |-- dataset_schemas.py
|   |-- kpi_definitions.py
|
|-- dashboard/
|   |-- __init__.py
|   |-- data_loader.py
|   |-- overview.py
|   |-- claims_dashboard.py
|   |-- hospital_dashboard.py
|   |-- customer_dashboard.py
|   |-- policy_dashboard.py
|   |-- financial_dashboard.py
|   |-- rejection_dashboard.py
|   |-- settlement_dashboard.py
|   |-- renewal_dashboard.py
|   |-- regional_dashboard.py
|
|-- pipelines/
|   |-- __init__.py
|   |-- cleaning_pipeline.py
|   |-- integration_pipeline.py
|   |-- analytics_pipeline.py
|
|-- src/
|   |-- ingestion/
|   |-- cleaning/
|   |-- preprocessing/
|   |-- integration/
|   |-- analytics/
|
|-- data/                 # Created locally; ignored by Git
|   |-- raw/
|   |-- processed/
|   |-- rejected/
|
|-- reports/              # Created locally; ignored by Git
~~~

Some folders and files are created as the project is developed. The local data and report folders are runtime directories, not source-controlled assets.

## Source datasets

The project expects eight CSV datasets. File names must match the names below because the pipelines use them to locate input files.

| Dataset | Expected file | Primary key |
|---|---|---|
| Customers | customers.csv | customer_id |
| Policies | policies.csv | policy_id |
| Claims | claims.csv | claim_id |
| Hospitals | hospitals.csv | hospital_id |
| Treatments | treatments.csv | treatment_id |
| Premium payments | premium_payments.csv | payment_id |
| Claim status history | claim_status.csv | claim_status_id |
| Policy renewals | policy_renewals.csv | renewal_id |

### Required columns

**1. customers.csv**

~~~text
customer_id, customer_name, age, gender, city, region
~~~

**2. policies.csv**

~~~text
policy_id, customer_id, policy_type, start_date, end_date, sum_insured, annual_premium, policy_status
~~~

**3. claims.csv**

~~~text
claim_id, customer_id, policy_id, hospital_id, treatment_id, claim_amount, claim_date
~~~

**4. hospitals.csv**

~~~text
hospital_id, hospital_name, city, region, network_status
~~~

**5. treatments.csv**

~~~text
treatment_id, treatment_name, treatment_category
~~~

**6. premium_payments.csv**

~~~text
payment_id, policy_id, payment_date, premium_amount, payment_status
~~~

**7. claim_status.csv**

~~~text
claim_status_id, claim_id, status, status_date, rejection_reason, settlement_date
~~~

**8. policy_renewals.csv**

~~~text
renewal_id, policy_id, renewal_date, renewal_status
~~~

Place the eight original files in:

~~~text
data/raw/
~~~

For example:

~~~text
data/raw/customers.csv
data/raw/policies.csv
data/raw/claims.csv
data/raw/hospitals.csv
data/raw/treatments.csv
data/raw/premium_payments.csv
data/raw/claim_status.csv
data/raw/policy_renewals.csv
~~~

Use the exact column names and consistent identifier values across related datasets. Keep identifiers such as C001, P001, and CL001 as text identifiers.

## Setup on Windows

### 1. Clone the repository

Open Command Prompt:

~~~cmd
git clone https://github.com/varma5359/insurance-analytics.git
cd insurance-analytics
~~~

### 2. Create a virtual environment

~~~cmd
python -m venv env
~~~

### 3. Activate the environment

~~~cmd
env\Scripts\activate
~~~

### 4. Upgrade pip and install dependencies

~~~cmd
python -m pip install --upgrade pip
pip install -r requirements.txt
~~~

### 5. Create the local data directories

~~~cmd
mkdir data
mkdir data\raw
mkdir data\processed
mkdir data\rejected
mkdir reports
~~~

Copy your eight source CSV files into data\raw\.

## Run the data pipelines

Run commands from the repository root with the virtual environment activated.

### Step 1 — Validate a source dataset

Example for the claims dataset:

~~~cmd
python -c "from src.ingestion.validate_dataset import validate_dataset; validate_dataset('data/raw/claims.csv', 'claims')"
~~~

Repeat for each dataset by changing the file path and dataset name.

### Step 2 — Clean and preprocess each dataset

Run the cleaning pipeline once for each of the eight datasets:

~~~cmd
python -c "from pipelines.cleaning_pipeline import run_cleaning_pipeline; run_cleaning_pipeline('data/raw/customers.csv', 'customers')"
python -c "from pipelines.cleaning_pipeline import run_cleaning_pipeline; run_cleaning_pipeline('data/raw/policies.csv', 'policies')"
python -c "from pipelines.cleaning_pipeline import run_cleaning_pipeline; run_cleaning_pipeline('data/raw/claims.csv', 'claims')"
python -c "from pipelines.cleaning_pipeline import run_cleaning_pipeline; run_cleaning_pipeline('data/raw/hospitals.csv', 'hospitals')"
python -c "from pipelines.cleaning_pipeline import run_cleaning_pipeline; run_cleaning_pipeline('data/raw/treatments.csv', 'treatments')"
python -c "from pipelines.cleaning_pipeline import run_cleaning_pipeline; run_cleaning_pipeline('data/raw/premium_payments.csv', 'premium_payments')"
python -c "from pipelines.cleaning_pipeline import run_cleaning_pipeline; run_cleaning_pipeline('data/raw/claim_status.csv', 'claim_status')"
python -c "from pipelines.cleaning_pipeline import run_cleaning_pipeline; run_cleaning_pipeline('data/raw/policy_renewals.csv', 'policy_renewals')"
~~~

The pipeline writes accepted records to data/processed/ using the _cleaned.csv suffix and rejected records to data/rejected/ using the _rejected.csv suffix.

### Step 3 — Integrate the cleaned datasets

Run this only after all eight cleaned datasets have been generated:

~~~cmd
python -c "from pipelines.integration_pipeline import run_integration_pipeline; run_integration_pipeline()"
~~~

Expected integrated outputs:

~~~text
data/processed/integrated_claims.csv
data/processed/integrated_policies.csv
~~~

### Step 4 — Generate business analytics reports

~~~cmd
python -c "from pipelines.analytics_pipeline import run_analytics_pipeline; run_analytics_pipeline()"
~~~

This generates the ten reports in the reports/ directory.

### Step 5 — Check generated files

~~~cmd
dir data\processed
dir data\rejected
dir reports
~~~

## Run the Streamlit dashboard

After generating the integrated datasets and analytics reports, start the application:

~~~cmd
streamlit run app.py
~~~

Streamlit displays a local URL in the terminal, usually:

~~~text
http://localhost:8501
~~~

Open that address in your browser. Stop the application with Ctrl+C in the terminal.

The dashboard reads:
- Integrated datasets from data/processed/.
- Analytics reports from reports/.

If these files are not present, the relevant pages display an informational message rather than fabricated results.

## Dashboard pages

The Streamlit application provides the following navigation pages:

| Page | Main information |
|---|---|
| Executive Dashboard | Business KPIs and overall performance summaries |
| Claims Analytics | Claim volumes, amounts, monthly trends, claim records, and review flags |
| Hospital Analytics | Hospital-wise claim counts and claim amounts |
| Customer Analytics | Claim distribution and claim amounts by age group |
| Policy Analytics | Policy portfolio, policy types, statuses, and sum insured |
| Premium Analytics | Expected and recorded collected premiums by region |
| Rejection Analytics | Regional rejection rates and rejection reasons |
| Settlement Analytics | Settled claim count and settlement turnaround summary |
| Renewal Analytics | Renewal status distribution and summary |
| Admin Upload | CSV preview, record/column counts, missing-value summary, and basic schema checks |

The dashboard uses the existing generated reports and integrated datasets. It does not create a new analytics result independently of the processing pipeline.

## Generated outputs

### Cleaned datasets

~~~text
data/processed/
    customers_cleaned.csv
    policies_cleaned.csv
    claims_cleaned.csv
    hospitals_cleaned.csv
    treatments_cleaned.csv
    premium_payments_cleaned.csv
    claim_status_cleaned.csv
    policy_renewals_cleaned.csv
~~~

### Rejected records

~~~text
data/rejected/
    customers_rejected.csv
    policies_rejected.csv
    claims_rejected.csv
    hospitals_rejected.csv
    treatments_rejected.csv
    premium_payments_rejected.csv
    claim_status_rejected.csv
    policy_renewals_rejected.csv
~~~

### Integrated datasets

~~~text
data/processed/
    integrated_claims.csv
    integrated_policies.csv
~~~

### Analytics reports

~~~text
reports/
    hospital_analysis.csv
    treatment_analysis.csv
    regional_analysis.csv
    customer_analysis.csv
    rejection_analysis.csv
    settlement_analysis.csv
    financial_analysis.csv
    renewal_analysis.csv
    trend_analysis.csv
    suspicious_claims.csv
~~~

These files are generated locally and are excluded from Git.

## Business rules and metric interpretation

- **Data validation:** Required-column checks, missing-value checks, duplicate checks, and configured business-rule checks help identify data-quality problems. Review rejected records before using results for business decisions.
- **Claim rejection rate:** Rejected claims divided by the claims included in the relevant analysis, multiplied by 100. Interpret it in the context of the selected data period and claim-status definition.
- **Settlement turnaround:** Settlement date minus claim date, measured in days. Only records with usable settlement dates are included in the settlement summary.
- **Premium collection ratio:** The current report compares recorded successful premium payments with annual premium values in the integrated policy data. It is a simple analytical ratio, not a period-based accounting reconciliation. It can exceed 100% when payment history spans periods or includes advance or other collections.
- **Renewal summary:** The report groups policies using the available summarized renewal status and renewal count. A production retention rate should define eligible policies and renewal windows before calculating a formal retention KPI.
- **Suspicious-claim flags:** The current checks use illustrative rules such as high claim amount, high usage of sum insured, and repeated same-customer/same-hospital/same-date patterns. Flags require human review and must not be treated as fraud conclusions.

## Weekly data refresh workflow

For a new weekly delivery:

1. Keep an unchanged copy of incoming source files for traceability.
2. Confirm that files use the expected dataset names and column schemas.
3. Validate each incoming dataset.
4. Run the cleaning pipeline for all datasets that have changed, while ensuring the eight cleaned datasets are mutually consistent.
5. Run the integration pipeline after all required cleaned datasets are ready.
6. Run the analytics pipeline to regenerate the reports.
7. Refresh or rerun the Streamlit dashboard and review the updated results.

**Important:** The current command-line pipelines process the file paths supplied to them and write to fixed output filenames. They do not yet provide automated weekly versioning, incremental ingestion, or duplicate prevention across separate weekly files. Plan and verify the data replacement/append strategy before using recurring production data.

The current Admin Upload page is a preview and basic schema-validation interface only. It does not save uploaded files, preserve upload history, authenticate administrators, or trigger the pipelines.

## Troubleshooting

### ModuleNotFoundError for a project package

Run commands from the repository root, not from inside src, dashboard, or pipelines.

Check that the virtual environment is activated and dependencies are installed:

~~~cmd
env\Scripts\activate
pip install -r requirements.txt
~~~

### Integrated datasets are missing

Confirm that all eight cleaned CSV files exist in data/processed/, then rerun:

~~~cmd
python -c "from pipelines.integration_pipeline import run_integration_pipeline; run_integration_pipeline()"
~~~

### Dashboard reports are missing

Generate the reports after integration:

~~~cmd
python -c "from pipelines.analytics_pipeline import run_analytics_pipeline; run_analytics_pipeline()"
~~~

### A dashboard page shows no data

Check the exact expected filenames and locations:
- data/processed/integrated_claims.csv
- data/processed/integrated_policies.csv
- The relevant report CSV under reports/

Also verify that source datasets contain the expected columns and compatible identifiers.

### Streamlit is not recognized

Use the module invocation:

~~~cmd
python -m streamlit run app.py
~~~

## Current scope and limitations

This is a learning and portfolio analytics project, not a certified insurance administration or claims adjudication system.

Current limitations include:

- CSV-based local storage rather than a transactional database.
- No user authentication or role-based access control.
- Admin uploads are previewed and schema-checked but are not persisted.
- Weekly ingestion is a manual command-line workflow.
- No automated scheduling, incremental load tracking, or upload audit history.
- Business metrics use the definitions described above and may need refinement for production reporting.
- Rule-based suspicious-claim indicators are not a fraud prediction system.
- No automated test suite is currently documented as part of the repository workflow.

## Possible future enhancements

- Persist uploads safely and maintain a dated raw-file archive.
- Add upload history, processing status, and validation summaries.
- Connect the Admin Upload page to ingestion, cleaning, integration, and analytics pipelines after defining safe overwrite/append and duplicate-handling rules.
- Add role-based access and authentication before exposing sensitive operational data.
- Add date and region filters across dashboard pages.
- Add formal KPI definitions for premium due, collections, renewal eligibility, and claim turnaround.
- Add automated tests and a repeatable deployment configuration.
- Consider a database and controlled access model if the project evolves beyond local CSV-based analysis.

## License

No license is specified in this repository at present. If you intend to permit reuse or redistribution, add an appropriate open-source license file.

## Author

**Repository:** https://github.com/varma5359/insurance-analytics
