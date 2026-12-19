import pandas as pd
import streamlit as st

from dashboard.data_loader import format_currency, load_dataset, load_report, show_bar_chart


PERIOD_DAYS = {
    "30 days": 30,
    "90 days": 90,
    "12 months": 365,
    "All time": None,
}


def _refresh_data() -> None:
    load_dataset.clear()
    load_report.clear()


def _render_claim_trend(data: pd.DataFrame, metric: str) -> None:
    dated_claims = data.dropna(subset=["claim_date"]).copy()
    if dated_claims.empty:
        st.info("Claim dates are unavailable for the selected filters.")
        return

    dated_claims["claim_month"] = (
        dated_claims["claim_date"].dt.to_period("M").astype(str)
    )
    trend = (
        dated_claims.groupby("claim_month", as_index=False)
        .agg(
            claim_count=("claim_id", "nunique"),
            claim_amount=("claim_amount", "sum"),
        )
        .tail(18)
    )
    value_column = "claim_amount" if metric == "Claim amount" else "claim_count"
    value_label = "Claim amount" if metric == "Claim amount" else "Claims"

    st.echarts_chart(
        {
            "tooltip": {"trigger": "axis", "valueFormatter": "compact"},
            "grid": {"left": 12, "right": 20, "top": 18, "bottom": 10, "containLabel": True},
            "dataset": {"source": trend},
            "xAxis": {"type": "category", "boundaryGap": False},
            "yAxis": {"type": "value", "axisLabel": {"formatter": "compact"}},
            "series": [
                {
                    "type": "line",
                    "name": value_label,
                    "encode": {"x": "claim_month", "y": value_column},
                    "showSymbol": False,
                    "smooth": True,
                    "areaStyle": {"opacity": 0.12},
                }
            ],
        },
        height=320,
        alt=f"Monthly {value_label.lower()} for the selected claims",
    )


def render_page() -> None:
    with st.container(horizontal=True, vertical_alignment="center"):
        st.title("Executive dashboard", icon=":material/monitoring:")
        st.button(
            "Refresh data",
            icon=":material/refresh:",
            type="tertiary",
            key="overview_refresh",
            on_click=_refresh_data,
        )

    st.caption(
        "An interactive, filterable view of claims performance and the insurance portfolio."
    )

    claims = load_dataset("integrated_claims.csv")
    policies = load_dataset("integrated_policies.csv")

    if claims.empty or policies.empty:
        st.warning(
            "Integrated claims or policy data is unavailable. "
            "Run the integration and analytics pipelines first.",
            icon=":material/database_off:",
        )
        return

    required_claim_columns = {"claim_id", "claim_amount", "claim_date", "region"}
    required_policy_columns = {
        "policy_id",
        "customer_id",
        "region",
        "policy_status",
        "total_premium_collected",
    }
    missing_claim_columns = sorted(required_claim_columns.difference(claims.columns))
    missing_policy_columns = sorted(required_policy_columns.difference(policies.columns))
    if missing_claim_columns or missing_policy_columns:
        missing = []
        if missing_claim_columns:
            missing.append(f"claims: {', '.join(missing_claim_columns)}")
        if missing_policy_columns:
            missing.append(f"policies: {', '.join(missing_policy_columns)}")
        st.error(f"Required dashboard fields are missing ({'; '.join(missing)}).")
        return

    claims = claims.copy()
    policies = policies.copy()
    claims["claim_date"] = pd.to_datetime(claims["claim_date"], errors="coerce")
    claims["claim_amount"] = pd.to_numeric(claims["claim_amount"], errors="coerce").fillna(0)
    claims["_status"] = (
        claims.get("status", pd.Series("Not recorded", index=claims.index))
        .astype("string")
        .str.strip()
        .replace("", pd.NA)
        .fillna("Not recorded")
    )

    latest_claim_date = claims["claim_date"].max()
    regions = sorted(claims["region"].dropna().astype(str).unique())
    statuses = sorted(claims["_status"].dropna().astype(str).unique())

    with st.container(border=True):
        st.subheader("Filters", icon=":material/tune:")
        period_col, region_col, status_col = st.columns(3)
        period = period_col.selectbox(
            "Claim period",
            list(PERIOD_DAYS),
            index=2,
            key="overview_period",
        )
        region = region_col.selectbox(
            "Region",
            ["All regions", *regions],
            key="overview_region",
        )
        selected_status = status_col.selectbox(
            "Claim status",
            ["All statuses", *statuses],
            key="overview_status",
        )

    filtered_claims = claims
    period_start = None
    period_days = PERIOD_DAYS[period]
    if period_days is not None and pd.notna(latest_claim_date):
        period_start = latest_claim_date - pd.Timedelta(days=period_days)
        filtered_claims = filtered_claims.loc[
            filtered_claims["claim_date"].between(period_start, latest_claim_date)
        ]
    if region != "All regions":
        filtered_claims = filtered_claims.loc[
            filtered_claims["region"].astype("string") == region
        ]
    if selected_status != "All statuses":
        filtered_claims = filtered_claims.loc[
            filtered_claims["_status"].str.casefold()
            == selected_status.casefold()
        ]

    filtered_policies = policies
    if region != "All regions":
        filtered_policies = filtered_policies.loc[
            filtered_policies["region"].astype("string") == region
        ]

    if filtered_claims.empty:
        st.info("No claims match the selected filters.")
        return

    total_claims = filtered_claims["claim_id"].nunique()
    total_amount = filtered_claims["claim_amount"].sum()
    rejected_claims = filtered_claims.loc[
        filtered_claims["_status"].str.casefold().eq("rejected"), "claim_id"
    ].nunique()
    rejection_rate = rejected_claims / total_claims * 100 if total_claims else 0

    claim_dates = filtered_claims["claim_date"]
    settlement_dates = pd.to_datetime(
        filtered_claims.get(
            "settlement_date", pd.Series(pd.NaT, index=filtered_claims.index)
        ),
        errors="coerce",
    )
    settlement_days = (settlement_dates - claim_dates).dt.days
    settlement_days = settlement_days.loc[settlement_days.ge(0)]
    average_settlement = (
        f"{settlement_days.mean():.1f} days" if not settlement_days.empty else "—"
    )

    policy_status = filtered_policies["policy_status"].astype("string").str.casefold()
    active_policies = filtered_policies.loc[
        policy_status == "active", "policy_id"
    ].nunique()
    total_customers = filtered_policies["customer_id"].nunique()
    premium_collected = pd.to_numeric(
        filtered_policies["total_premium_collected"], errors="coerce"
    ).fillna(0).sum()

    st.caption(
        f"Showing {total_claims:,} claims"
        + (
            f" from {period_start:%d %b %Y} to {latest_claim_date:%d %b %Y}"
            if period_start is not None and pd.notna(latest_claim_date)
            else " across all available claim dates"
        )
        + f" · Policy metrics are filtered by region ({region.lower()})."
    )

    with st.grid("auto", min_column_width=190, gap="medium"):
        st.metric("Claims", f"{total_claims:,}", border=True, height="stretch")
        st.metric("Incurred amount", format_currency(total_amount), border=True, height="stretch")
        st.metric("Rejection rate", f"{rejection_rate:.1f}%", border=True, height="stretch")
        st.metric("Average settlement", average_settlement, border=True, height="stretch")
        st.metric("Active policies", f"{active_policies:,}", border=True, height="stretch")
        st.metric("Premium collected", format_currency(premium_collected), border=True, height="stretch")
        st.metric("Covered customers", f"{total_customers:,}", border=True, height="stretch")

    st.subheader("Claims performance", icon=":material/insights:")
    trend_col, status_col = st.columns(2)
    with trend_col:
        with st.container(border=True):
            st.markdown("**Monthly trend**")
            trend_metric = st.segmented_control(
                "Trend metric",
                ["Claim amount", "Claim count"],
                default="Claim amount",
                key="overview_trend_metric",
                label_visibility="collapsed",
            )
            _render_claim_trend(filtered_claims, trend_metric or "Claim amount")

    with status_col:
        with st.container(border=True):
            st.markdown("**Claim status mix**")
            status_summary = (
                filtered_claims["_status"]
                .value_counts()
                .rename_axis("status")
                .reset_index(name="claims")
            )
            st.echarts_chart(
                {
                    "tooltip": {"trigger": "item", "valueFormatter": "compact"},
                    "legend": {"orient": "vertical", "right": 4, "top": "middle"},
                    "dataset": {"source": status_summary},
                    "series": [
                        {
                            "type": "pie",
                            "radius": ["48%", "72%"],
                            "center": ["38%", "50%"],
                            "encode": {"itemName": "status", "value": "claims"},
                            "label": {"formatter": "{b}: {d}%"},
                        }
                    ],
                },
                height=320,
                alt="Share of claims in each status for the selected filters",
            )

    region_summary = (
        filtered_claims.assign(
            region=filtered_claims["region"].fillna("Not recorded")
        )
        .groupby("region", as_index=False)
        .agg(total_claim_amount=("claim_amount", "sum"))
        .sort_values("total_claim_amount", ascending=False)
    )
    hospital_summary = (
        filtered_claims.assign(
            hospital_name=filtered_claims.get(
                "hospital_name", pd.Series("Not recorded", index=filtered_claims.index)
            ).fillna("Not recorded")
        )
        .groupby("hospital_name", as_index=False)
        .agg(total_claim_amount=("claim_amount", "sum"))
        .sort_values("total_claim_amount", ascending=False)
        .head(10)
    )
    treatment_summary = (
        filtered_claims.assign(
            treatment_name=filtered_claims.get(
                "treatment_name", pd.Series("Not recorded", index=filtered_claims.index)
            ).fillna("Not recorded")
        )
        .groupby("treatment_name", as_index=False)
        .agg(total_claim_amount=("claim_amount", "sum"))
        .sort_values("total_claim_amount", ascending=False)
        .head(10)
    )

    region_col, hospital_col = st.columns(2)
    with region_col:
        with st.container(border=True):
            st.markdown("**Claim exposure by region**")
            show_bar_chart(
                region_summary,
                "region",
                "total_claim_amount",
                alt="Incurred claim amount grouped by region",
            )
    with hospital_col:
        with st.container(border=True):
            st.markdown("**Top hospitals by claim amount**")
            show_bar_chart(
                hospital_summary,
                "hospital_name",
                "total_claim_amount",
                alt="Highest claim amounts across the leading hospitals",
            )

    with st.container(border=True):
        st.markdown("**Top treatments by claim amount**")
        show_bar_chart(
            treatment_summary,
            "treatment_name",
            "total_claim_amount",
            alt="Highest claim amounts across the leading treatment categories",
        )

    recent_columns = [
        column
        for column in (
            "claim_id",
            "claim_date",
            "region",
            "hospital_name",
            "claim_amount",
            "_status",
        )
        if column in filtered_claims.columns or column == "_status"
    ]
    recent_claims = (
        filtered_claims.sort_values("claim_date", ascending=False, na_position="last")
        .loc[:, recent_columns]
        .head(10)
        .rename(columns={"_status": "status"})
    )
    with st.container(border=True):
        st.markdown("**Recent claims**")
        st.dataframe(
            recent_claims,
            hide_index=True,
            height=360,
            alt="Most recent claims matching the selected filters",
        )
        export_columns = [
            column
            for column in (
                "claim_id",
                "claim_date",
                "region",
                "hospital_name",
                "claim_amount",
                "status",
            )
            if column in filtered_claims.columns or column == "status"
        ]
        export_data = filtered_claims.loc[
            :, [column for column in export_columns if column != "status"]
        ].copy()
        export_data["status"] = filtered_claims["_status"]
        st.download_button(
            "Download filtered claims",
            data=export_data.to_csv(index=False).encode("utf-8"),
            file_name="filtered_claims.csv",
            mime="text/csv",
            icon=":material/download:",
            key="overview_download_claims",
        )

    with st.expander("How to read these metrics", icon=":material/info:"):
        st.caption(
            "Claim metrics and charts use the selected claim period, region, and status. "
            "Policy counts and collected premium use the selected region across the "
            "available policy portfolio. Settlement time is measured from claim date "
            "to settlement date."
        )
