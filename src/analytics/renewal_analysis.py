
def analyze_policy_renewals(policies_data):

    print("\n========== POLICY RENEWAL ANALYSIS ==========")

    data = policies_data.copy()

    data["renewal_status"] = (
        data["renewal_status"]
        .fillna("No Renewal Record")
        .astype("string")
        .str.strip()
    )

    renewal_summary = data.groupby(
        "renewal_status"
    ).agg(
        total_policies=("policy_id", "nunique"),
        total_renewals=("renewal_count", "sum")
    ).reset_index()

    print(renewal_summary.to_string(index=False))

    return renewal_summary
