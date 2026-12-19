
from config.business_rules import DATE_COLUMNS

from src.preprocessing.date_features import add_date_features
from src.preprocessing.claim_features import add_claim_features
from src.preprocessing.customer_features import add_customer_features
from src.preprocessing.policy_features import add_policy_features
from src.preprocessing.financial_features import add_financial_features


def transform_dataset(data, dataset_name):

    print("\n========== PREPROCESSING STARTED ==========")

    data = data.copy()

    # Step 1: Create date features
    data = add_date_features(
        data,
        DATE_COLUMNS.get(dataset_name, [])
    )

    # Step 2: Claim features
    if dataset_name == "claims":

        data = add_claim_features(data)

    # Step 3: Customer features
    elif dataset_name == "customers":

        data = add_customer_features(data)

    # Step 4: Policy features
    elif dataset_name == "policies":

        data = add_policy_features(data)

        data = add_financial_features(data)

    print("\nPreprocessing completed.")

    return data
