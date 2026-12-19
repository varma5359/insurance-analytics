
import pandas as pd


def analyze_settlement_time(claims_data):

    print("\n========== SETTLEMENT ANALYSIS ==========")

    data = claims_data.copy()

    data["claim_date"] = pd.to_datetime(
        data["claim_date"], errors="coerce"
    )

    data["settlement_date"] = pd.to_datetime(
        data["settlement_date"], errors="coerce"
    )

    settled_data = data[
        data["settlement_date"].notna()
    ].copy()

    settled_data["settlement_days"] = (
        settled_data["settlement_date"]
        - settled_data["claim_date"]
    ).dt.days

    settled_data = settled_data[
        settled_data["settlement_days"] >= 0
    ]

    if settled_data.empty:

        print("No settled claims available for analysis.")

        return pd.DataFrame(columns=[
            "total_settled_claims",
            "average_settlement_days",
            "minimum_settlement_days",
            "maximum_settlement_days"
        ])

    settlement_summary = pd.DataFrame([{
        "total_settled_claims": len(settled_data),
        "average_settlement_days": round(
            settled_data["settlement_days"].mean(), 2
        ),
        "minimum_settlement_days": settled_data["settlement_days"].min(),
        "maximum_settlement_days": settled_data["settlement_days"].max()
    }])

    print(settlement_summary.to_string(index=False))

    return settlement_summary
