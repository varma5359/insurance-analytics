
def analyze_regional_claims(claims_data):

    print("\n========== REGIONAL CLAIM ANALYSIS ==========")

    data = claims_data.copy()

    data["status"] = (
        data["status"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    data["is_rejected"] = (
        data["status"] == "rejected"
    ).astype(int)

    regional_summary = data.groupby("region").agg(
        total_claims=("claim_id", "count"),
        rejected_claims=("is_rejected", "sum"),
        total_claim_amount=("claim_amount", "sum")
    ).reset_index()

    regional_summary["rejection_rate_pct"] = (
        regional_summary["rejected_claims"]
        / regional_summary["total_claims"] * 100
    ).round(2)

    regional_summary = regional_summary.sort_values(
        by="rejection_rate_pct",
        ascending=False
    )

    print(regional_summary.to_string(index=False))

    return regional_summary
