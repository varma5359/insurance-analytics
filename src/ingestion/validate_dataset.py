
from config.dataset_schemas import DATASET_SCHEMAS, PRIMARY_KEYS

from src.ingestion.file_reader import read_csv_file
from src.ingestion.schema_validator import validate_schema
from src.ingestion.missing_value_validator import validate_missing_values
from src.ingestion.duplicate_validator import validate_duplicates
from src.ingestion.business_validator import validate_business_rules


def validate_dataset(file_path, dataset_name):

    print("\n========== DATASET VALIDATION ==========")

    # Step 1: Check dataset name
    if dataset_name not in DATASET_SCHEMAS:

        print("Unknown dataset:", dataset_name)

        return None

    # Step 2: Read CSV file
    data = read_csv_file(file_path)

    if data is None:
        return None

    # Step 3: Validate required columns
    print("\n--- Schema Validation ---")

    missing_columns = validate_schema(
        data,
        DATASET_SCHEMAS[dataset_name]
    )

    # Step 4: Validate missing values
    print("\n--- Missing Value Validation ---")

    missing_values = validate_missing_values(data)

    # Step 5: Validate duplicate IDs
    print("\n--- Duplicate Validation ---")

    primary_key = PRIMARY_KEYS[dataset_name]

    duplicate_rows = validate_duplicates(
        data,
        primary_key
    )

    # Step 6: Validate business rules
    print("\n--- Business Rule Validation ---")

    invalid_records = validate_business_rules(
        data,
        dataset_name
    )

    # Step 7: Display final summary
    print("\n========== VALIDATION SUMMARY ==========")

    print("Dataset:", dataset_name)
    print("Total records:", len(data))
    print("Missing columns:", len(missing_columns))
    print("Columns with missing values:", len(missing_values))
    print("Duplicate records:", len(duplicate_rows))

    total_business_issues = sum(
        len(rows)
        for rows in invalid_records.values()
    )

    print("Business rule issues:", total_business_issues)

    print("\nValidation completed.")

    # Return results for future modules
    return {
        "data": data,
        "missing_columns": missing_columns,
        "missing_values": missing_values,
        "duplicate_rows": duplicate_rows,
        "invalid_records": invalid_records
    }
