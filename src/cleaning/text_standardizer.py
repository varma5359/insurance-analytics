
def standardize_text(data):

    data = data.copy()

    for column in data.select_dtypes(include=["object"]).columns:

        data[column] = (
            data[column]
            .str.strip()
            .str.replace(r"\s+", " ", regex=True)
        )

    print("Text standardization completed.")

    return data
