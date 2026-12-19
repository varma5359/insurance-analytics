
import streamlit as st

from dashboard.data_loader import (
    load_report,
    show_table,
    show_bar_chart
)


def render_page():

    st.title("Customer Analytics")

    st.caption(
        "Understand customer claim patterns by age group."
    )

    customer = load_report("customer_analysis.csv")

    if customer.empty:
        st.warning("Customer analytics report is unavailable.")
        return

    total_claims = customer["total_claims"].sum()

    total_amount = customer["total_claim_amount"].sum()

    col1, col2 = st.columns(2)

    col1.metric("Total Customer Claims", int(total_claims))

    col2.metric(
        "Total Claim Amount",
        f"₹{total_amount:,.0f}"
    )

    st.divider()

    st.subheader("Claims by Age Group")

    show_bar_chart(
        customer,
        "age_group",
        "total_claims"
    )

    st.subheader("Claim Amount by Age Group")

    show_bar_chart(
        customer,
        "age_group",
        "total_claim_amount"
    )

    st.subheader("Customer Analysis Details")

    show_table(
        customer,
        alt="Customer claim counts and amounts grouped by age group",
    )
