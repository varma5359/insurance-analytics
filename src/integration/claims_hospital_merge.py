def merge_claims_hospitals(claims, hospitals):

    print("\nCombining claims and hospitals...")

    merged_data = claims.merge(
        hospitals,
        on="hospital_id",
        how="left",
        validate="many_to_one",
        suffixes=("", "_hospital")
    )

    print("Claims:", len(claims))
    print("Integrated records:", len(merged_data))

    return merged_data