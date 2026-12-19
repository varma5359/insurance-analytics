import pandas as pd


def summarize_policy_renewals(renewals):

    print("\nSummarizing policy renewals...")

    data = renewals.copy()

    data["renewal_date"] = pd.to_datetime(
        data["renewal_date"],
        errors="coerce"
    )

    # Sort renewals by date
    data = data.sort_values("renewal_date")

    # Count renewals for every policy
    renewal_counts = data.groupby(
        "policy_id"
    ).size().reset_index(name="renewal_count")

    # Get latest renewal record
    latest_renewals = data.drop_duplicates(
        subset="policy_id",
        keep="last"
    )

    # Keep only useful columns
    latest_renewals = latest_renewals[
        ["policy_id", "renewal_date", "renewal_status"]
    ]

    # Combine renewal count and latest status
    renewal_summary = renewal_counts.merge(
        latest_renewals,
        on="policy_id",
        how="left",
        validate="one_to_one"
    )

    print("Policies with renewal records:", len(renewal_summary))

    return renewal_summary