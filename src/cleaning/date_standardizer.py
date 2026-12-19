
import pandas as pd


def standardize_dates(data, date_columns):

    data = data.copy()

    for column in date_columns:

        if column in data.columns:

            data[column] = pd.to_datetime(
                data[column],
                errors="coerce"
            )

    print("Date standardization completed.")

    return data
