
from config.business_rules import (
    REQUIRED_VALUES,
    NUMERIC_COLUMNS,
    DATE_COLUMNS
)

from config.dataset_schemas import (
    DATASET_SCHEMAS,
    PRIMARY_KEYS
)

from src.cleaning.text_standardizer import standardize_text
from src.cleaning.datatype_converter import convert_numeric_columns
from src.cleaning.date_standardizer import standardize_dates
from src.cleaning.missing_value_handler import handle_missing_values
from src.cleaning.duplicate_handler import handle_duplicates

from src.ingestion.schema_validator import validate_schema
from src.ingestion.business_validator import validate_business_rules


def clean_dataset(data, dataset_name):

    print("\n========== DATA CLEANING STARTED ==========")

    data = data.copy()

    # Step 1: Check required columns
    missing_columns = validate_schema(
        data,
        DATASET_SCHEMAS[dataset_name]
    )

    if len(missing_columns) > 0:

        print("Cannot clean dataset because columns are missing.")

        return None, None

    # Step 2: Standardize text
    print("\n--- Text Standardization ---")

    data = standardize_text(data)

    # Step 3: Convert numeric columns
    print("\n--- Numeric Conversion ---")

    data = convert_numeric_columns(
        data,
        NUMERIC_COLUMNS.get(dataset_name, [])
    )

    # Step 4: Standardize dates
    print("\n--- Date Standardization ---")

    data = standardize_dates(
        data,
        DATE_COLUMNS.get(dataset_name, [])
    )

    rejected_parts = []

    # Step 5: Handle missing mandatory values
    print("\n--- Missing Value Handling ---")

    data, missing_rejected = handle_missing_values(
        data,
        REQUIRED_VALUES[dataset_name]
    )

    rejected_parts.append(missing_rejected)

    # Step 6: Handle duplicate primary keys
    print("\n--- Duplicate Handling ---")

    data, duplicate_rejected = handle_duplicates(
        data,
        PRIMARY_KEYS[dataset_name]
    )

    rejected_parts.append(duplicate_rejected)

    # Step 7: Handle invalid business values
    print("\n--- Business Rule Handling ---")

    invalid_records = validate_business_rules(
        data,
        dataset_name
    )

    invalid_indices = set()

    for column, invalid_rows in invalid_records.items():

        invalid_indices.update(invalid_rows.index.tolist())

    business_rejected = data[
        data.index.isin(invalid_indices)
    ].copy()

    if len(business_rejected) > 0:

        business_rejected["rejection_reason"] = (
            "Invalid business value"
        )

    data = data[
        ~data.index.isin(invalid_indices)
    ].copy()

    rejected_parts.append(business_rejected)

    # Step 8: Combine all rejected records
    rejected_data = rejected_parts

    if len(rejected_data) > 0:

        import pandas as pd

        rejected_data = pd.concat(
            rejected_data,
            ignore_index=True
        )

    else:

        rejected_data = data.iloc[0:0].copy()

    print("\n========== CLEANING SUMMARY ==========")

    print("Clean records:", len(data))
    print("Rejected records:", len(rejected_data))

    print("\nData cleaning completed.")

    return data, rejected_data
