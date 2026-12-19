
import pandas as pd
from pathlib import Path # os


def read_csv_file(file_path):

    file_path = Path(file_path)

    # Check whether the file exists
    if not file_path.exists():
        print("Error: File does not exist.")
        return None

    # Check whether it is a CSV file
    if file_path.suffix.lower() != ".csv":
        print("Error: Please upload a CSV file.")
        return None

    try:
        data = pd.read_csv(file_path)

        print("CSV file loaded successfully.")
        print("Rows:", len(data))
        print("Columns:", len(data.columns))

        return data

    except Exception as error:
        print("Error reading CSV:", error)
        return None
