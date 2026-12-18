
import json
import pandas as pd
import streamlit as st

st.set_page_config(page_title="India VIX Forecast", layout="wide")
st.title("India VIX Forecasting Dashboard")
st.caption("ARIMA (1,0,1) | Five Years Daily Data | 21 Trading-Day Forecast")

with open("india_vix_model.json") as f:
    m = json.load(f)

# Market overview
st.subheader("Market Overview")

c1, c2, c3 = st.columns(3)
c1.metric("Latest India VIX", f"{m['latest_vix']:.2f}")
c2.metric("21st Day Forecast", f"{m['forecast_21st_day']:.4f}")
c3.metric("Latest Data Date", m["latest_date"])

# Model performance
st.subheader("Model Performance")

c1, c2 = st.columns(2)
c1.metric("Naive Test RMSE", f"{m['naive_test_rmse']:.4f}")
c2.metric("ARIMA Test RMSE", f"{m['arima_test_rmse']:.4f}")

if m["model_status"] == "Deprecated":
    st.warning("MODEL DEPRECATED: Naive model performs better.")
else:
    st.success("ARIMA MODEL RETAINED: Matches or outperforms Naive.")

# Forecast
st.subheader("India VIX - Next 21 Trading Days")

forecast_df = pd.DataFrame({
    "Forecast": m["forecast_path"],
    "Lower 95% CI": m["lower_95"],
    "Upper 95% CI": m["upper_95"]
}, index=[f"Day {i}" for i in range(1, m["forecast_steps"] + 1)])

st.line_chart(forecast_df)
st.dataframe(forecast_df.round(4), use_container_width=True)

# Model coefficients
st.subheader("ARIMA Model Coefficients")
st.json(m["coefficients"])

st.caption("Forecast generated using the latest available historical data.")
