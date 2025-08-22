import streamlit as st
import pandas as pd
import os
import altair as alt

# Import your data loader
from src.data_prep import load_financial_csv

# Paths
REV_PATH = "data/MAV_Financial Planning Revenue.csv"
EXP_PATH = "data/MAV_Financial Planning Expenditure.csv"
REV_FORECAST_PATH = "data/revenue_forecast.csv"
EXP_FORECAST_PATH = "data/expenditure_forecast.csv"

st.set_page_config(page_title="Financial Forecast Dashboard", layout="wide")

st.title("📊 Financial Forecast Dashboard")
st.markdown("This dashboard shows historical financial data and ML-based forecasts for the next fiscal year.")

# Load CSVs
@st.cache_data
def load_data():
    rev_hist = load_financial_csv(REV_PATH, "Revenue")
    exp_hist = load_financial_csv(EXP_PATH, "Expenditure")

    rev_forecast = pd.read_csv(REV_FORECAST_PATH) if os.path.exists(REV_FORECAST_PATH) else None
    exp_forecast = pd.read_csv(EXP_FORECAST_PATH) if os.path.exists(EXP_FORECAST_PATH) else None

    return rev_hist, exp_hist, rev_forecast, exp_forecast

rev_hist, exp_hist, rev_forecast, exp_forecast = load_data()

# Tabs
tab1, tab2 = st.tabs(["📈 Revenue", "📉 Expenditure"])

# ---------------- Revenue Tab ----------------
with tab1:
    st.subheader("Historical Revenue (Past Year)")
    st.dataframe(rev_hist)

    if rev_forecast is not None:
        st.subheader("Forecasted Revenue (Next Fiscal Year)")
        st.dataframe(rev_forecast)

        # Filters
        rev_accounts = rev_forecast["G/L Account"].unique()
        rev_account = st.selectbox("Select Revenue Account", rev_accounts)

        filtered_rev = rev_forecast[rev_forecast["G/L Account"] == rev_account]

        # Chart
        rev_chart = (
            alt.Chart(filtered_rev)
            .mark_line(point=True)
            .encode(
                x=alt.X("MonthNum:O", title="Month"),
                y=alt.Y("Revenue:Q", title="Revenue"),
                tooltip=["Month", "Revenue"]
            )
            .properties(title=f"Forecasted Revenue - {rev_account}")
        )

        st.altair_chart(rev_chart, use_container_width=True)

# ---------------- Expenditure Tab ----------------
with tab2:
    st.subheader("Historical Expenditure (Past Year)")
    st.dataframe(exp_hist)

    if exp_forecast is not None:
        st.subheader("Forecasted Expenditure (Next Fiscal Year)")
        st.dataframe(exp_forecast)

        # Filters
        exp_accounts = exp_forecast["G/L Account"].unique()
        exp_account = st.selectbox("Select Expenditure Account", exp_accounts)

        filtered_exp = exp_forecast[exp_forecast["G/L Account"] == exp_account]

        # Chart
        exp_chart = (
            alt.Chart(filtered_exp)
            .mark_line(point=True, color="red")
            .encode(
                x=alt.X("MonthNum:O", title="Month"),
                y=alt.Y("Expenditure:Q", title="Expenditure"),
                tooltip=["Month", "Expenditure"]
            )
            .properties(title=f"Forecasted Expenditure - {exp_account}")
        )

        st.altair_chart(exp_chart, use_container_width=True)
