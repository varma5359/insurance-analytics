
import streamlit as st

from dashboard.overview import render_page as show_overview
from dashboard.claims_dashboard import render_page as show_claims
from dashboard.hospital_dashboard import render_page as show_hospitals
from dashboard.customer_dashboard import render_page as show_customers
from dashboard.policy_dashboard import render_page as show_policies
from dashboard.financial_dashboard import render_page as show_financial
from dashboard.rejection_dashboard import render_page as show_rejections
from dashboard.settlement_dashboard import render_page as show_settlements
from dashboard.renewal_dashboard import render_page as show_renewals

from admin.upload import render_page as show_upload


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Insurance analytics",
    page_icon=":material/health_and_safety:",
    layout="wide",
    initial_sidebar_state="expanded",
)


with st.sidebar:
    st.title("Insurance BI", icon=":material/health_and_safety:")
    st.caption("Claims and portfolio intelligence")
    st.divider()
    selected_page = st.radio(
        "Workspace",
        [
            "Executive Dashboard",
            "Claims Analytics",
            "Hospital Analytics",
            "Customer Analytics",
            "Policy Analytics",
            "Premium Analytics",
            "Rejection Analytics",
            "Settlement Analytics",
            "Renewal Analytics",
            "Admin Upload"
        ],
        key="workspace_page",
    )
    st.divider()
    st.caption("Insurance claims management")
    st.caption("Analytics · Portfolio · Operations")

st.title("Insurance analytics", icon=":material/monitoring:")
st.caption("Health insurance performance, portfolio health, and claims intelligence")

if selected_page == "Executive Dashboard":
    show_overview()
elif selected_page == "Claims Analytics":
    show_claims()
elif selected_page == "Hospital Analytics":
    show_hospitals()
elif selected_page == "Customer Analytics":
    show_customers()
elif selected_page == "Policy Analytics":
    show_policies()
elif selected_page == "Premium Analytics":
    show_financial()
elif selected_page == "Rejection Analytics":
    show_rejections()
elif selected_page == "Settlement Analytics":
    show_settlements()
elif selected_page == "Renewal Analytics":
    show_renewals()
elif selected_page == "Admin Upload":
    show_upload()

st.caption("Internal analytics workspace · Metrics reflect the latest integrated datasets")
