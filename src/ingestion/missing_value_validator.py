
def validate_missing_values(data):

    missing_values = data.isnull().sum()

    # Display only columns containing missing values
    missing_values = missing_values[missing_values > 0]

    if len(missing_values) == 0:
        print("No missing values found.")

    else:
        print("Missing values found:")
        print(missing_values)

    return missing_values
