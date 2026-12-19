import pandas as pd
from pathlib import Path

from src.integration.master_dataset import (
    build_integrated_claims,
    build_integrated_policies
)


def run_integration_pipeline():

    print("\n====================================")
    print("INSURANCE DATA INTEGRATION PIPELINE")
    print("====================================")

    # Step 1: Load all cleaned datasets
    data_folder = Path("data/processed")

    dataset_names = [
        "customers",
        "policies",
        "claims",
        "hospitals",
        "treatments",
        "premium_payments",
        "claim_status",
        "policy_renewals"
    ]

    datasets = {}

    for name in dataset_names:

        file_path = data_folder / (name + "_cleaned.csv")

        if not file_path.exists():

            print("Missing cleaned dataset:", file_path)

            return None

        datasets[name] = pd.read_csv(file_path)

        print(name, "loaded:", len(datasets[name]), "records")

    # Step 2: Build integrated claims
    integrated_claims = build_integrated_claims(
        datasets["claims"],
        datasets["customers"],
        datasets["policies"],
        datasets["hospitals"],
        datasets["treatments"],
        datasets["claim_status"]
    )

    # Step 3: Build integrated policies
    integrated_policies = build_integrated_policies(
        datasets["customers"],
        datasets["policies"],
        datasets["premium_payments"],
        datasets["policy_renewals"]
    )

    # Step 4: Create output folder
    output_folder = Path("data/processed")
    output_folder.mkdir(parents=True, exist_ok=True)

    # Step 5: Save integrated datasets
    claims_file = output_folder / "integrated_claims.csv"
    policies_file = output_folder / "integrated_policies.csv"

    integrated_claims.to_csv(
        claims_file,
        index=False
    )

    integrated_policies.to_csv(
        policies_file,
        index=False
    )

    print("\n====================================")
    print("INTEGRATION COMPLETED")
    print("====================================")

    print("Integrated claims:", len(integrated_claims))
    print("Integrated policies:", len(integrated_policies))

    print("Claims output:", claims_file)
    print("Policies output:", policies_file)

    return integrated_claims, integrated_policies