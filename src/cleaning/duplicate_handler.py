
def handle_duplicates(data, primary_key):

    # Identify all duplicate IDs
    duplicate_mask = data.duplicated(
        subset=primary_key,
        keep=False
    )

    # Separate duplicate records
    rejected_data = data[duplicate_mask].copy()

    rejected_data["rejection_reason"] = (
        "Duplicate primary key: " + primary_key
    )

    # Keep only records with unique IDs
    cleaned_data = data[~duplicate_mask].copy()

    print("Duplicate records rejected:", len(rejected_data))
    print("Unique records remaining:", len(cleaned_data))

    return cleaned_data, rejected_data
