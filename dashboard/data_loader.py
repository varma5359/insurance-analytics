
from pathlib import Path

import pandas as pd
import streamlit as st


PROJECT_FOLDER = Path(__file__).resolve().parents[1]
REPORT_FOLDER = PROJECT_FOLDER / "reports"
DATA_FOLDER = PROJECT_FOLDER / "data" / "processed"


@st.cache_data(ttl=300)
def load_report(file_name: str) -> pd.DataFrame:

    file_path = REPORT_FOLDER / file_name

    if file_path.exists():
        return pd.read_csv(file_path)

    return pd.DataFrame()


@st.cache_data(ttl=300)
def load_dataset(file_name: str) -> pd.DataFrame:

    file_path = DATA_FOLDER / file_name

    if file_path.exists():
        return pd.read_csv(file_path)

    return pd.DataFrame()


def show_table(data: pd.DataFrame, *, alt: str = "Analytics records") -> None:

    if data.empty:
        st.info("No records available.")
    else:
        st.dataframe(
            data,
            width="stretch",
            hide_index=True,
            alt=alt,
        )


def show_bar_chart(
    data: pd.DataFrame,
    category: str,
    value: str,
    *,
    alt: str | None = None,
) -> None:

    if data.empty:
        st.info("No data available for this chart.")
        return

    if category not in data.columns or value not in data.columns:
        st.warning(
            f"Required columns are missing: {category}, {value}"
        )
        return

    chart_data = data[[category, value]].copy()

    chart_data[value] = pd.to_numeric(
        chart_data[value], errors="coerce"
    )

    chart_data = chart_data.dropna()

    if chart_data.empty:
        st.info("No valid chart values available.")
        return

    chart_data = chart_data.sort_values(value, ascending=False)
    chart_height = min(640, max(260, 62 + 24 * len(chart_data)))
    st.echarts_chart(
        {
            "tooltip": {
                "trigger": "axis",
                "axisPointer": {"type": "shadow"},
                "valueFormatter": "compact",
            },
            "grid": {
                "left": 12,
                "right": 20,
                "top": 12,
                "bottom": 12,
                "containLabel": True,
            },
            "dataset": {"source": chart_data},
            "xAxis": {
                "type": "value",
                "axisLabel": {"formatter": "compact"},
            },
            "yAxis": {
                "type": "category",
                "inverse": True,
                "axisTick": {"show": False},
            },
            "series": [
                {
                    "type": "bar",
                    "encode": {"x": value, "y": category},
                    "barMaxWidth": 24,
                }
            ],
        },
        height=chart_height,
        alt=alt
        or (
            f"{value.replace('_', ' ').capitalize()} grouped by "
            f"{category.replace('_', ' ')}"
        ),
    )


def show_metric_row(metrics: list[tuple[str, str]]) -> None:
    with st.grid("auto", min_column_width=190, gap="medium"):
        for label, value in metrics:
            st.metric(label, value, border=True, height="stretch")


def format_currency(value: float) -> str:

    return "₹{:,.0f}".format(
        0 if pd.isna(value) else value
    )
