
import pandas as pd


def analyze_monthly_claim_trends(claims_data):

    print("\n========== MONTHLY CLAIM TREND ANALYSIS ==========")

    data = claims_data.copy()

    data["claim_date"] = pd.to_datetime(
        data["claim_date"], errors="coerce"
    )

    data = data.dropna(subset=["claim_date"])

    data["claim_month"] = (
        data["claim_date"].dt.to_period("M").astype(str)
    )

    monthly_summary = data.groupby(
        "claim_month"
    ).agg(
        total_claims=("claim_id", "count"),
        total_claim_amount=("claim_amount", "sum"),
        average_claim_amount=("claim_amount", "mean")
    ).reset_index()

    monthly_summary["average_claim_amount"] = (
        monthly_summary["average_claim_amount"].round(2)
    )

    print(monthly_summary.to_string(index=False))

    return monthly_summary
