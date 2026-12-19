
def analyze_hospital_claims(claims_data):

    print("\n========== HOSPITAL CLAIM ANALYSIS ==========")

    hospital_summary = claims_data.groupby(
        ["hospital_id", "hospital_name"]
    ).agg(
        total_claims=("claim_id", "count"),
        total_claim_amount=("claim_amount", "sum"),
        average_claim_amount=("claim_amount", "mean"),
        highest_claim_amount=("claim_amount", "max")
    ).reset_index()

    hospital_summary = hospital_summary.sort_values(
        by="total_claim_amount",
        ascending=False
    )

    hospital_summary["total_claim_amount"] = (
        hospital_summary["total_claim_amount"].round(2)
    )

    hospital_summary["average_claim_amount"] = (
        hospital_summary["average_claim_amount"].round(2)
    )

    print(hospital_summary.to_string(index=False))

    return hospital_summary
