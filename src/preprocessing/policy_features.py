
def add_policy_features(data):

    data = data.copy()

    if "start_date" in data.columns and "end_date" in data.columns:

        data["policy_duration_days"] = (
            data["end_date"] - data["start_date"]
        ).dt.days

    print("Policy features created.")

    return data
