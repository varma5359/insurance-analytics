
import streamlit as st

from dashboard.data_loader import (
    load_report,
    show_table,
    show_bar_chart
)


def render_page():

    st.title("Premium Analytics")

    st.caption(
        "Monitor premium collections and regional financial performance."
    )

    financial = load_report("financial_analysis.csv")

    if financial.empty:
        st.warning("Financial report is unavailable.")
        return

    total_expected = financial["expected_premium"].sum()

    total_collected = financial["collected_premium"].sum()

    collection_rate = (
        total_collected / total_expected * 100
        if total_expected > 0 else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Expected Premium",
        f"₹{total_expected:,.0f}"
    )

    col2.metric(
        "Collected Premium",
        f"₹{total_collected:,.0f}"
    )

    col3.metric(
        "Collection Ratio",
        f"{collection_rate:.2f}%"
    )

    st.divider()

    st.subheader("Regional Premium Collection")

    show_bar_chart(
        financial,
        "region",
        "collected_premium"
    )

    st.subheader("Regional Collection Rate")

    show_bar_chart(
        financial,
        "region",
        "collection_rate_pct"
    )

    st.subheader("Financial Summary")

    show_table(
        financial,
        alt="Expected and collected premiums summarized by region",
    )
