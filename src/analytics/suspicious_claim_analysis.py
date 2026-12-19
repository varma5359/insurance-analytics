import pandas as pd


def identify_suspicious_claims(claims_data):

    print("\n========== SUSPICIOUS CLAIM ANALYSIS ==========")

    data = claims_data.copy()

    data["claim_amount"] = pd.to_numeric(
        data["claim_amount"], errors="coerce"
    )

    data["sum_insured"] = pd.to_numeric(
        data["sum_insured"], errors="coerce"
    )

    data["claim_date"] = pd.to_datetime(
        data["claim_date"], errors="coerce"
    )

    # Rule 1: High claim amount
    data["high_claim_flag"] = (
        data["claim_amount"] >= 100000
    )

    # Rule 2: Claim amount uses at least 80% of sum insured
    data["high_coverage_usage_flag"] = (
        (data["sum_insured"] > 0)
        & (data["claim_amount"] >= data["sum_insured"] * 0.80)
    )

    # Rule 3: Multiple claims from the same customer,
    # at the same hospital, on the same date
    data["repeated_same_day_flag"] = data.duplicated(
        subset=["customer_id", "hospital_id", "claim_date"],
        keep=False
    )

    data["suspicious_reason"] = ""

    for index, row in data.iterrows():

        reasons = []

        if row["high_claim_flag"]:
            reasons.append("High claim amount")

        if row["high_coverage_usage_flag"]:
            reasons.append("Claim uses at least 80% of sum insured")

        if row["repeated_same_day_flag"]:
            reasons.append("Multiple claims at same hospital on same date")

        data.at[index, "suspicious_reason"] = "; ".join(reasons)

    suspicious_data = data[
        data["suspicious_reason"] != ""
    ].copy()

    print("Total claims checked:", len(data))

    print("Claims flagged for review:", len(suspicious_data))

    if not suspicious_data.empty:

        print(
            suspicious_data[
                [
                    "claim_id",
                    "customer_id",
                    "claim_amount",
                    "suspicious_reason"
                ]
            ].to_string(index=False)
        )

    return suspicious_data