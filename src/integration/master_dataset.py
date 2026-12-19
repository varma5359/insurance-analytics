
from src.integration.customer_policy_merge import merge_customer_policy
from src.integration.claims_hospital_merge import merge_claims_hospitals
from src.integration.claims_treatment_merge import merge_claims_treatments
from src.integration.claim_status_merge import get_latest_claim_status
from src.integration.premium_policy_merge import summarize_premium_payments
from src.integration.renewal_policy_merge import summarize_policy_renewals


def build_integrated_claims(
    claims,
    customers,
    policies,
    hospitals,
    treatments,
    claim_status
):

    print("\n========== BUILDING CLAIM MASTER DATASET ==========")

    # Step 1: Add customer details
    data = claims.merge(
        customers,
        on="customer_id",
        how="left",
        validate="many_to_one",
        suffixes=("", "_customer")
    )

    # Step 2: Add policy details
    data = data.merge(
        policies,
        on="policy_id",
        how="left",
        validate="many_to_one",
        suffixes=("", "_policy")
    )

    # Step 3: Add hospital details
    data = merge_claims_hospitals(data, hospitals)

    # Step 4: Add treatment details
    data = merge_claims_treatments(data, treatments)

    # Step 5: Get latest status for each claim
    latest_status = get_latest_claim_status(claim_status)

    data = data.merge(
        latest_status,
        on="claim_id",
        how="left",
        validate="one_to_one",
        suffixes=("", "_status")
    )

    print("Claim master records:", len(data))

    # Step 6: Check unmatched relationships
    check_unmatched_records(
        data,
        [
            "customer_name",
            "policy_type",
            "hospital_name",
            "treatment_name",
            "status"
        ]
    )

    # IMPORTANT: Return the integrated DataFrame
    return data


def build_integrated_policies(
    customers,
    policies,
    payments,
    renewals
):

    print("\n========== BUILDING POLICY MASTER DATASET ==========")

    # Step 1: Add customer information
    data = merge_customer_policy(customers, policies)

    # Step 2: Summarize payments
    payment_summary = summarize_premium_payments(payments)

    data = data.merge(
        payment_summary,
        on="policy_id",
        how="left",
        validate="one_to_one"
    )

    # Step 3: Summarize renewals
    renewal_summary = summarize_policy_renewals(renewals)

    data = data.merge(
        renewal_summary,
        on="policy_id",
        how="left",
        validate="one_to_one",
        suffixes=("", "_renewal")
    )

    # Step 4: Handle policies without successful payments
    data["total_premium_collected"] = (
        data["total_premium_collected"].fillna(0)
    )

    data["successful_payment_count"] = (
        data["successful_payment_count"].fillna(0)
    )

    data["renewal_count"] = (
        data["renewal_count"].fillna(0)
    )

    print("Policy master records:", len(data))

    return data


def check_unmatched_records(integrated_data, columns):

    print("\n========== UNMATCHED RELATIONSHIP CHECK ==========")

    for column in columns:

        if column in integrated_data.columns:

            unmatched_count = integrated_data[column].isna().sum()

            print(
                column,
                "unmatched records:",
                unmatched_count
            )
