
def validate_duplicates(data, primary_key):

    # Check whether the primary key exists
    if primary_key not in data.columns:

        print("Primary key column is missing:", primary_key)

        return data.iloc[0:0]

    # Find all rows with duplicate IDs
    duplicate_rows = data[
        data.duplicated(
            subset=primary_key,
            keep=False
        )
    ]

    if len(duplicate_rows) == 0:
        print("No duplicate records found.")

    else:
        print("Duplicate records found:")
        print(duplicate_rows)

    return duplicate_rows
