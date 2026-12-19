
def validate_schema(data, required_columns):

    actual_columns = list(data.columns)

    missing_columns = []

    for column in required_columns:

        if column not in actual_columns:
            missing_columns.append(column)

    if len(missing_columns) == 0:
        print("Schema validation passed.")

    else:
        print("Schema validation failed.")
        print("Missing columns:", missing_columns)

    return missing_columns
