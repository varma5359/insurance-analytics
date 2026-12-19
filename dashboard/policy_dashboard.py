
import streamlit as st

from dashboard.data_loader import (
    load_dataset,
    show_table,
    show_bar_chart
)


def render_page():

    st.title("Policy Analytics")

    st.caption(
        "Monitor the insurance policy portfolio."
    )

    policies = load_dataset("integrated_policies.csv")

    if policies.empty:
        st.warning("Integrated policy data is unavailable.")
        return

    total_policies = policies["policy_id"].nunique()

    total_customers = policies["customer_id"].nunique()

    total_coverage = policies["sum_insured"].sum()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Policies", total_policies)

    col2.metric("Total Customers", total_customers)

    col3.metric(
        "Total Sum Insured",
        f"₹{total_coverage:,.0f}"
    )

    st.divider()

    if "policy_type" in policies.columns:

        st.subheader("Policies by Type")

        policy_summary = policies.groupby(
            "policy_type"
        ).size().reset_index(name="total_policies")

        show_bar_chart(
            policy_summary,
            "policy_type",
            "total_policies"
        )

    if "policy_status" in policies.columns:

        st.subheader("Policies by Status")

        status_summary = policies.groupby(
            "policy_status"
        ).size().reset_index(name="total_policies")

        show_bar_chart(
            status_summary,
            "policy_status",
            "total_policies"
        )

    st.subheader("Policy Records")

    show_table(
        policies,
        alt="Insurance policy records with customer and coverage details",
    )
