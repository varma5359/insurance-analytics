
def add_claim_features(data):

    data = data.copy()

    if "claim_amount" in data.columns:

        data["claim_amount_thousands"] = (
            data["claim_amount"] / 1000
        )

    print("Claim features created.")

    return data
