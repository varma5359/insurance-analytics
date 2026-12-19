
import streamlit as st

from dashboard.data_loader import (
    load_dataset,
    load_report,
    show_bar_chart,
    show_table,
    show_metric_row,
    format_currency
)


def render_page():

    st.title("Executive Dashboard")

    st.caption(
        "Overall health insurance business performance."
    )

    claims = load_dataset("integrated_claims.csv")
    policies = load_dataset("integrated_policies.csv")

    hospital = load_report("hospital_analysis.csv")
    regional = load_report("regional_analysis.csv")
    treatment = load_report("treatment_analysis.csv")
    trend = load_report("trend_analysis.csv")
    settlement = load_report("settlement_analysis.csv")

    if claims.empty or policies.empty:

        st.warning(
            "Integrated data is missing. "
            "Run Modules 3 and 4 first."
        )
        return

    total_claims = len(claims)

    total_amount = claims["claim_amount"].sum()

    total_policies = policies["policy_id"].nunique()

    premium = policies["total_premium_collected"].sum()

    rejected = 0

    if "status" in claims.columns:

        rejected = (
            claims["status"]
            .astype("string")
            .str.lower()
            .str.strip() == "rejected"
        ).sum()

    rejection_rate = (
        rejected / total_claims * 100
        if total_claims else 0
    )

    average_settlement = 0

    if not settlement.empty:
        average_settlement = settlement[
            "average_settlement_days"
        ].iloc[0]

    st.subheader("Business KPIs")

    show_metric_row([
        ("Total Claims", f"{total_claims:,}"),
        ("Claim Amount", format_currency(total_amount)),
        ("Total Policies", f"{total_policies:,}")
    ])

    show_metric_row([
        ("Premium Collected", format_currency(premium)),
        ("Rejection Rate", f"{rejection_rate:.2f}%"),
        ("Avg. Settlement", f"{average_settlement} days")
    ])

    st.divider()

    st.subheader("Claim Performance")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Hospital-wise Claim Amount")
        show_bar_chart(
            hospital,
            "hospital_name",
            "total_claim_amount"
        )

    with col2:
        st.write("Regional Claim Amount")
        show_bar_chart(
            regional,
            "region",
            "total_claim_amount"
        )

    col3, col4 = st.columns(2)

    with col3:

        st.write("Monthly Claim Trend")

        if not trend.empty:
            st.echarts_chart(
                {
                    "tooltip": {"trigger": "axis", "valueFormatter": "compact"},
                    "dataset": {"source": trend},
                    "xAxis": {"type": "category"},
                    "yAxis": {
                        "type": "value",
                        "axisLabel": {"formatter": "compact"},
                    },
                    "series": [
                        {
                            "type": "line",
                            "encode": {
                                "x": "claim_month",
                                "y": "total_claim_amount",
                            },
                            "showSymbol": False,
                            "smooth": True,
                        }
                    ],
                },
                alt="Monthly incurred claim amounts across the reporting period",
            )
        else:
            st.info("Monthly trend data unavailable.")

    with col4:
        st.write("Treatment-wise Claim Amount")
        show_bar_chart(
            treatment,
            "treatment_name",
            "total_claim_amount"
        )

    st.divider()

    st.subheader("Regional Performance")

    show_table(
        regional,
        alt="Claim totals and rejection rates across regions",
    )
