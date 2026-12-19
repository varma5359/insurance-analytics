
from pathlib import Path

from src.ingestion.file_reader import read_csv_file
from src.cleaning.data_cleaner import clean_dataset
from src.preprocessing.data_transformer import transform_dataset


def run_cleaning_pipeline(file_path, dataset_name):

    print("\n================================")
    print("INSURANCE CLEANING PIPELINE")
    print("================================")

    # Step 1: Read original CSV
    data = read_csv_file(file_path)

    if data is None:
        return None

    # Step 2: Clean the dataset
    cleaned_data, rejected_data = clean_dataset(
        data,
        dataset_name
    )

    if cleaned_data is None:
        return None

    # Step 3: Create analytical features
    processed_data = transform_dataset(
        cleaned_data,
        dataset_name
    )

    # Step 4: Create output folders
    processed_folder = Path("data/processed")
    rejected_folder = Path("data/rejected")

    processed_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    rejected_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    # Step 5: Save cleaned dataset
    processed_file = processed_folder / (
        dataset_name + "_cleaned.csv"
    )

    processed_data.to_csv(
        processed_file,
        index=False
    )

    # Step 6: Save rejected records
    rejected_file = rejected_folder / (
        dataset_name + "_rejected.csv"
    )

    rejected_data.to_csv(
        rejected_file,
        index=False
    )

    print("\n================================")
    print("PIPELINE COMPLETED")
    print("================================")

    print("Clean records:", len(processed_data))
    print("Rejected records:", len(rejected_data))

    print("Processed file:", processed_file)
    print("Rejected file:", rejected_file)

    return processed_data, rejected_data
