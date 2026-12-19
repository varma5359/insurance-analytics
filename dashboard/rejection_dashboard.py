
import streamlit as st

from dashboard.data_loader import (
    load_report,
    show_table,
    show_bar_chart
)


def render_page():

    st.title("Rejection Analytics")

    st.caption(
        "Analyze rejected claims and identify common rejection reasons."
    )

    regional = load_report("regional_analysis.csv")

    rejection = load_report("rejection_analysis.csv")

    if regional.empty and rejection.empty:
        st.warning("Rejection reports are unavailable.")
        return

    if not regional.empty:

        total_claims = regional["total_claims"].sum()

        rejected_claims = regional["rejected_claims"].sum()

        rejection_rate = (
            rejected_claims / total_claims * 100
            if total_claims > 0 else 0
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Claims", int(total_claims))

        col2.metric("Rejected Claims", int(rejected_claims))

        col3.metric(
            "Overall Rejection Rate",
            f"{rejection_rate:.2f}%"
        )

        st.divider()

        st.subheader("Regional Rejection Rate")

        show_bar_chart(
            regional,
            "region",
            "rejection_rate_pct"
        )

        st.subheader("Regional Rejection Details")

        show_table(
            regional,
            alt="Claim and rejection totals summarized by region",
        )

    st.divider()

    st.subheader("Rejection Reasons")

    if not rejection.empty:

        show_bar_chart(
            rejection,
            "rejection_reason",
            "rejected_claims"
        )

        show_table(
            rejection,
            alt="Rejected claim counts and amounts grouped by rejection reason",
        )

    else:
        st.info("No rejected claims are recorded.")
