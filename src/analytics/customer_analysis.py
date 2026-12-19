
import pandas as pd


def analyze_customer_claims(claims_data):

    print("\n========== CUSTOMER CLAIM ANALYSIS ==========")

    data = claims_data.copy()

    data["age"] = pd.to_numeric(
        data["age"], errors="coerce"
    )

    data["age_group"] = pd.cut(
        data["age"],
        bins=[0, 25, 40, 60, 120],
        labels=[
            "18-25",
            "26-40",
            "41-60",
            "Above 60"
        ],
        include_lowest=True
    )

    customer_summary = data.groupby(
        "age_group",
        observed=False
    ).agg(
        total_claims=("claim_id", "count"),
        total_claim_amount=("claim_amount", "sum"),
        average_claim_amount=("claim_amount", "mean")
    ).reset_index()

    customer_summary["average_claim_amount"] = (
        customer_summary["average_claim_amount"].round(2)
    )

    print(customer_summary.to_string(index=False))

    return customer_summary
