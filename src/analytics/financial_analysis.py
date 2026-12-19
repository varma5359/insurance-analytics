def analyze_premium_collection(policies_data):

    print("\n========== PREMIUM COLLECTION ANALYSIS ==========")

    data = policies_data.copy()

    data["annual_premium"] = data["annual_premium"].fillna(0)
    data["total_premium_collected"] = (
        data["total_premium_collected"].fillna(0)
    )

    total_expected_premium = data["annual_premium"].sum()

    total_collected_premium = (
        data["total_premium_collected"].sum()
    )

    collection_rate = 0

    if total_expected_premium > 0:
        collection_rate = (
            total_collected_premium / total_expected_premium
        ) * 100

    financial_summary = data.groupby("region").agg(
        total_policies=("policy_id", "nunique"),
        expected_premium=("annual_premium", "sum"),
        collected_premium=("total_premium_collected", "sum")
    ).reset_index()

    financial_summary["collection_rate_pct"] = (
        financial_summary["collected_premium"]
        / financial_summary["expected_premium"].replace(0, float("nan"))
        * 100
    ).round(2)

    print("Total expected premium:", total_expected_premium)

    print("Total collected premium:", total_collected_premium)

    print("Overall collection rate:", round(collection_rate, 2), "%")

    print("\nRegional financial summary:")

    print(financial_summary.to_string(index=False))

    return financial_summary