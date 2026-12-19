
import streamlit as st

from dashboard.data_loader import (
    load_report,
    show_table,
    show_bar_chart
)


def render_page():

    st.title("Hospital Analytics")

    st.caption(
        "Hospital-wise claim performance and cost analysis."
    )

    hospital = load_report("hospital_analysis.csv")

    if hospital.empty:
        st.warning("Hospital report is unavailable.")
        return

    total_claims = hospital["total_claims"].sum()

    total_amount = hospital["total_claim_amount"].sum()

    col1, col2 = st.columns(2)

    col1.metric("Total Claims", int(total_claims))

    col2.metric(
        "Total Claim Amount",
        f"₹{total_amount:,.0f}"
    )

    st.divider()

    st.subheader("Hospital Claim Amount Comparison")

    show_bar_chart(
        hospital,
        "hospital_name",
        "total_claim_amount"
    )

    st.subheader("Hospital Claim Volume")

    show_bar_chart(
        hospital,
        "hospital_name",
        "total_claims"
    )

    st.subheader("Hospital Performance Details")

    show_table(
        hospital,
        alt="Claim volume and amounts grouped by hospital",
    )
