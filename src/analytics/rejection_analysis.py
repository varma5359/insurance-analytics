
def analyze_claim_rejections(claims_data):

    print("\n========== CLAIM REJECTION ANALYSIS ==========")

    data = claims_data.copy()

    data["status"] = (
        data["status"].astype("string").str.strip().str.lower()
    )

    rejected_data = data[
        data["status"] == "rejected"
    ].copy()

    rejected_data["rejection_reason"] = (
        rejected_data["rejection_reason"]
        .fillna("Not specified")
    )

    rejection_summary = rejected_data.groupby(
        "rejection_reason"
    ).agg(
        rejected_claims=("claim_id", "count"),
        total_rejected_amount=("claim_amount", "sum")
    ).reset_index()

    rejection_summary = rejection_summary.sort_values(
        by="rejected_claims",
        ascending=False
    )

    print(rejection_summary.to_string(index=False))

    return rejection_summary
