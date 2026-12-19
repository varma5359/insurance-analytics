
import pandas as pd


def convert_numeric_columns(data, numeric_columns):

    data = data.copy()

    for column in numeric_columns:

        if column in data.columns:

            data[column] = pd.to_numeric(
                data[column],
                errors="coerce"
            )

    print("Numeric column conversion completed.")

    return data
