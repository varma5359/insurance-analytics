
import streamlit as st

from dashboard.data_loader import (
    load_report,
    show_table
)


def render_page():

    st.title("Settlement Analytics")

    st.caption(
        "Analyze claim settlement turnaround time."
    )

    settlement = load_report("settlement_analysis.csv")

    if settlement.empty:
        st.info("No settlement report is available.")
        return

    total_settled = settlement[
        "total_settled_claims"
    ].iloc[0]

    average_days = settlement[
        "average_settlement_days"
    ].iloc[0]

    minimum_days = settlement[
        "minimum_settlement_days"
    ].iloc[0]

    maximum_days = settlement[
        "maximum_settlement_days"
    ].iloc[0]

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Settled Claims",
        int(total_settled)
    )

    col2.metric(
        "Average Settlement Time",
        f"{average_days} Days"
    )

    col3, col4 = st.columns(2)

    col3.metric(
        "Minimum Settlement Time",
        f"{minimum_days} Days"
    )

    col4.metric(
        "Maximum Settlement Time",
        f"{maximum_days} Days"
    )

    st.divider()

    st.subheader("Settlement Summary")

    show_table(
        settlement,
        alt="Summary of overall claim settlement turnaround times",
    )

    st.info(
        "Settlement turnaround is calculated using "
        "settlement date minus claim date."
    )
