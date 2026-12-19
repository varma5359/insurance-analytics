import pandas as pd
def summarize_premium_payments(payments):

    print("\nSummarizing premium payments...")

    data = payments.copy()

    # Standardize payment status
    data["payment_status"] = (
        data["payment_status"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    # Convert payment amount to numeric
    data["premium_amount"] = pd.to_numeric(
        data["premium_amount"],
        errors="coerce"
    )

    # Only successful payments count as collections
    successful_payments = data[
        data["payment_status"].isin(
            ["paid", "successful", "completed"]
        )
    ].copy()

    # Calculate policy-level payment summary
    payment_summary = successful_payments.groupby(
        "policy_id"
    ).agg(
        total_premium_collected=("premium_amount", "sum"),
        successful_payment_count=("payment_id", "count")
    ).reset_index()

    print("Policies with successful payments:", len(payment_summary))

    return payment_summary