def merge_customer_policy(customers, policies):

    print("\nCombining customers and policies...")

    # Match customers with their policies
    merged_data = policies.merge(
        customers,
        on="customer_id",
        how="left",
        validate="many_to_one",
        suffixes=("_policy", "_customer")
    )

    print("Policies:", len(policies))
    print("Integrated records:", len(merged_data))

    return merged_data