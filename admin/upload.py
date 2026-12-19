
import streamlit as st
import pandas as pd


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


def render_page():

    st.title("Admin Data Management")

    st.caption(
        "Upload and validate weekly insurance datasets."
    )

    st.info(
        "This version previews and validates CSV files. "
        "It does not yet save files to the production data folders."
    )

    selected_dataset = st.selectbox(
        "Select Dataset",
        list(DATASET_SCHEMAS.keys())
    )

    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"]
    )

    if uploaded_file is None:
        st.info("Please select a dataset and upload a CSV file.")
        return

    try:

        data = pd.read_csv(uploaded_file)

        st.success("CSV file loaded successfully.")

        st.subheader("Dataset Information")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Records", len(data))

        col2.metric("Total Columns", len(data.columns))

        col3.metric(
            "Missing Values",
            int(data.isna().sum().sum())
        )

        st.subheader("Dataset Preview")

        st.dataframe(
            data.head(20),
            width="stretch",
            hide_index=True,
            alt="First twenty rows from the uploaded dataset",
        )

        required_columns = DATASET_SCHEMAS[selected_dataset]

        missing_columns = [
            column
            for column in required_columns
            if column not in data.columns
        ]

        extra_columns = [
            column
            for column in data.columns
            if column not in required_columns
        ]

        st.subheader("Schema Validation")

        if not missing_columns:

            st.success("All required columns are present.")

        else:

            st.error("Required columns are missing.")

            st.write(missing_columns)

        if extra_columns:

            st.warning("Additional columns detected.")

            st.write(extra_columns)

        if not missing_columns:

            st.success(
                "Basic schema validation passed. "
                "Full data validation will run through Module 1."
            )

        st.subheader("Column-wise Missing Values")

        missing_summary = data.isna().sum().reset_index()

        missing_summary.columns = [
            "column_name",
            "missing_count"
        ]

        st.dataframe(
            missing_summary,
            width="stretch",
            hide_index=True,
            alt="Missing value counts for each uploaded column",
        )

    except Exception as error:

        st.error(f"Unable to process CSV: {error}")
