
def add_financial_features(data):

    data = data.copy()

    if (
        "annual_premium" in data.columns
        and "sum_insured" in data.columns
    ):

        data["premium_to_coverage_pct"] = (
            data["annual_premium"]
            / data["sum_insured"]
        ) * 100

    print("Financial features created.")

    return data
