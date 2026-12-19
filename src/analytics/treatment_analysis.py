
def analyze_treatment_claims(claims_data):

    print("\n========== TREATMENT CLAIM ANALYSIS ==========")

    treatment_summary = claims_data.groupby(
        ["treatment_id", "treatment_name", "treatment_category"]
    ).agg(
        total_claims=("claim_id", "count"),
        total_claim_amount=("claim_amount", "sum"),
        average_claim_amount=("claim_amount", "mean")
    ).reset_index()

    treatment_summary = treatment_summary.sort_values(
        by="total_claim_amount",
        ascending=False
    )

    treatment_summary["average_claim_amount"] = (
        treatment_summary["average_claim_amount"].round(2)
    )

    print(treatment_summary.to_string(index=False))

    return treatment_summary
