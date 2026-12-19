
# Required columns for all insurance datasets

DATASET_SCHEMAS = {

    "customers": [
        "customer_id",
        "customer_name",
        "age",
        "gender",
        "city",
        "region"
    ],

    "policies": [
        "policy_id",
        "customer_id",
        "policy_type",
        "start_date",
        "end_date",
        "sum_insured",
        "annual_premium",
        "policy_status"
    ],

    "claims": [
        "claim_id",
        "customer_id",
        "policy_id",
        "hospital_id",
        "treatment_id",
        "claim_amount",
        "claim_date"
    ],

    "hospitals": [
        "hospital_id",
        "hospital_name",
        "city",
        "region",
        "network_status"
    ],

    "treatments": [
        "treatment_id",
        "treatment_name",
        "treatment_category"
    ],

    "premium_payments": [
        "payment_id",
        "policy_id",
        "payment_date",
        "premium_amount",
        "payment_status"
    ],

    "claim_status": [
        "claim_status_id",
        "claim_id",
        "status",
        "status_date",
        "rejection_reason",
        "settlement_date"
    ],

    "policy_renewals": [
        "renewal_id",
        "policy_id",
        "renewal_date",
        "renewal_status"
    ]

}


# Primary key for each dataset

PRIMARY_KEYS = {

    "customers": "customer_id",
    "policies": "policy_id",
    "claims": "claim_id",
    "hospitals": "hospital_id",
    "treatments": "treatment_id",
    "premium_payments": "payment_id",
    "claim_status": "claim_status_id",
    "policy_renewals": "renewal_id"

}
