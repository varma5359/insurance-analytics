
# Mandatory columns: records missing these values will be rejected

REQUIRED_VALUES = {

    "customers": [
        "customer_id",
        "customer_name",
        "age"
    ],

    "policies": [
        "policy_id",
        "customer_id",
        "start_date",
        "sum_insured",
        "annual_premium"
    ],

    "claims": [
        "claim_id",
        "customer_id",
        "policy_id",
        "claim_amount",
        "claim_date"
    ],

    "hospitals": [
        "hospital_id",
        "hospital_name"
    ],

    "treatments": [
        "treatment_id",
        "treatment_name"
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
        "status_date"
    ],

    "policy_renewals": [
        "renewal_id",
        "policy_id",
        "renewal_date",
        "renewal_status"
    ]
}


# Numerical columns

NUMERIC_COLUMNS = {

    "customers": ["age"],

    "policies": [
        "sum_insured",
        "annual_premium"
    ],

    "claims": ["claim_amount"],

    "premium_payments": ["premium_amount"]

}


# Date columns

DATE_COLUMNS = {

    "policies": ["start_date", "end_date"],

    "claims": ["claim_date"],

    "premium_payments": ["payment_date"],

    "claim_status": ["status_date", "settlement_date"],

    "policy_renewals": ["renewal_date"]

}


# ID columns that should be standardized as text

ID_COLUMNS = {

    "customers": ["customer_id"],

    "policies": ["policy_id", "customer_id"],

    "claims": [
        "claim_id",
        "customer_id",
        "policy_id",
        "hospital_id",
        "treatment_id"
    ],

    "hospitals": ["hospital_id"],

    "treatments": ["treatment_id"],

    "premium_payments": ["payment_id", "policy_id"],

    "claim_status": ["claim_status_id", "claim_id"],

    "policy_renewals": ["renewal_id", "policy_id"]

}
