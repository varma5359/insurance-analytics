
def handle_missing_values(data, required_columns):

    # Find rows with missing mandatory values
    missing_mask = data[required_columns].isnull().any(axis=1)

    # Separate rejected records
    rejected_data = data[missing_mask].copy()

    # Add rejection reason
    rejected_data["rejection_reason"] = (
        "Missing mandatory value"
    )

    # Keep records with all mandatory values
    cleaned_data = data[~missing_mask].copy()

    print("Records with missing mandatory values:", len(rejected_data))
    print("Records remaining:", len(cleaned_data))

    return cleaned_data, rejected_data
