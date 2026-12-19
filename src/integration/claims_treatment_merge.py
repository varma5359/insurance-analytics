def merge_claims_treatments(claims, treatments):

    print("\nCombining claims and treatments...")

    merged_data = claims.merge(
        treatments,
        on="treatment_id",
        how="left",
        validate="many_to_one",
        suffixes=("", "_treatment")
    )

    print("Claims:", len(claims))
    print("Integrated records:", len(merged_data))

    return merged_data