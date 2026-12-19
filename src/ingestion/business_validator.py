
import pandas as pd


def validate_business_rules(data, dataset_name):

    invalid_records = {}

    if dataset_name == "claims":

        if "claim_amount" in data.columns:

            amount = pd.to_numeric(
                data["claim_amount"],
                errors="coerce"
            )

            invalid_rows = data[
                data["claim_amount"].notna()
                & (amount.isna() | (amount < 0))
            ]

            invalid_records["claim_amount"] = invalid_rows

    elif dataset_name == "customers":

        if "age" in data.columns:

            age = pd.to_numeric(
                data["age"],
                errors="coerce"
            )

            invalid_rows = data[
                data["age"].notna()
                & (age.isna() | (age < 0) | (age > 120))
            ]

            invalid_records["age"] = invalid_rows

    elif dataset_name == "policies":

        if "sum_insured" in data.columns:

            coverage = pd.to_numeric(
                data["sum_insured"],
                errors="coerce"
            )

            invalid_records["sum_insured"] = data[
                data["sum_insured"].notna()
                & (coverage.isna() | (coverage <= 0))
            ]

        if "annual_premium" in data.columns:

            premium = pd.to_numeric(
                data["annual_premium"],
                errors="coerce"
            )

            invalid_records["annual_premium"] = data[
                data["annual_premium"].notna()
                & (premium.isna() | (premium < 0))
            ]

    elif dataset_name == "premium_payments":

        if "premium_amount" in data.columns:

            amount = pd.to_numeric(
                data["premium_amount"],
                errors="coerce"
            )

            invalid_records["premium_amount"] = data[
                data["premium_amount"].notna()
                & (amount.isna() | (amount < 0))
            ]

    for column, rows in invalid_records.items():

        print(
            "Invalid records in",
            column,
            ":",
            len(rows)
        )

    return invalid_records
