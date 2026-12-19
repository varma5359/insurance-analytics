
def add_date_features(data, date_columns):

    data = data.copy()

    for column in date_columns:

        if column not in data.columns:
            continue

        data[column + "_year"] = data[column].dt.year

        data[column + "_month"] = data[column].dt.month

        data[column + "_quarter"] = data[column].dt.quarter

    print("Date features created.")

    return data
