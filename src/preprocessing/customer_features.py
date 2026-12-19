
import pandas as pd


def add_customer_features(data):

    data = data.copy()

    if "age" in data.columns:

        data["age_group"] = pd.cut(
            data["age"],
            bins=[-1, 17, 30, 45, 60, 120],
            labels=[
                "0-17",
                "18-30",
                "31-45",
                "46-60",
                "61-120"
            ]
        )

    print("Customer features created.")

    return data
