
import streamlit as st

from dashboard.data_loader import (
    load_report,
    show_table,
    show_bar_chart
)


def render_page():

    st.title("Renewal Analytics")

    st.caption(
        "Monitor policy renewal activity and retention."
    )

    renewal = load_report("renewal_analysis.csv")

    if renewal.empty:
        st.warning("Renewal report is unavailable.")
        return

    total_policies = renewal["total_policies"].sum()

    renewed_policies = renewal.loc[
        renewal["renewal_status"].str.lower() == "renewed",
        "total_policies"
    ].sum()

    renewal_rate = (
        renewed_policies / total_policies * 100
        if total_policies > 0 else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Policies in Renewal Summary",
        int(total_policies)
    )

    col2.metric(
        "Renewed Policies",
        int(renewed_policies)
    )

    col3.metric(
        "Renewal Rate",
        f"{renewal_rate:.2f}%"
    )

    st.divider()

    st.subheader("Renewal Status Distribution")

    show_bar_chart(
        renewal,
        "renewal_status",
        "total_policies"
    )

    st.subheader("Renewal Summary")

    show_table(
        renewal,
        alt="Policy counts and renewal totals grouped by renewal status",
    )
