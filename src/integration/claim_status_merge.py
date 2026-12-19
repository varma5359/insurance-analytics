import pandas as pd


def get_latest_claim_status(claim_status):

    print("\nFinding latest claim status...")

    data = claim_status.copy()

    data["status_date"] = pd.to_datetime(
        data["status_date"],
        errors="coerce"
    )

    # Sort status records by date
    data = data.sort_values("status_date")

    # Keep the latest record for each claim
    latest_status = data.drop_duplicates(
        subset="claim_id",
        keep="last"
    )

    print("Original status records:", len(claim_status))
    print("Latest status records:", len(latest_status))

    return latest_status