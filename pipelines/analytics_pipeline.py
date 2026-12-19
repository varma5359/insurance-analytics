
import pandas as pd
from pathlib import Path

from src.analytics.analytics_report import generate_analytics_report


def run_analytics_pipeline():

    print("\n========================================")
    print("INSURANCE BUSINESS ANALYTICS PIPELINE")
    print("========================================")

    # Step 1: Locate integrated datasets
    data_folder = Path("data/processed")

    claims_file = data_folder / "integrated_claims.csv"
    policies_file = data_folder / "integrated_policies.csv"

    # Step 2: Check files
    if not claims_file.exists():

        print("Missing file:", claims_file)

        return None

    if not policies_file.exists():

        print("Missing file:", policies_file)

        return None

    # Step 3: Load datasets
    claims_data = pd.read_csv(claims_file)

    policies_data = pd.read_csv(policies_file)

    print("Integrated claims loaded:", len(claims_data))

    print("Integrated policies loaded:", len(policies_data))

    # Step 4: Check essential columns
    required_claim_columns = [
        "claim_id",
        "customer_id",
        "policy_id",
        "hospital_id",
        "treatment_id",
        "claim_amount",
        "claim_date",
        "customer_name",
        "age",
        "region",
        "hospital_name",
        "treatment_name",
        "treatment_category",
        "sum_insured",
        "status",
        "rejection_reason",
        "settlement_date"
    ]

    required_policy_columns = [
        "policy_id",
        "region",
        "annual_premium",
        "total_premium_collected",
        "successful_payment_count",
        "renewal_count",
        "renewal_status"
    ]

    missing_claim_columns = [
        column for column in required_claim_columns
        if column not in claims_data.columns
    ]

    missing_policy_columns = [
        column for column in required_policy_columns
        if column not in policies_data.columns
    ]

    if missing_claim_columns:

        print("Missing claim columns:", missing_claim_columns)

        return None

    if missing_policy_columns:

        print("Missing policy columns:", missing_policy_columns)

        return None

    # Step 5: Run business analytics
    reports = generate_analytics_report(
        claims_data,
        policies_data
    )

    print("\n========================================")
    print("ANALYTICS PIPELINE COMPLETED")
    print("========================================")

    print("Total reports generated:", len(reports))

    print("Report location: reports/")

    return reports
