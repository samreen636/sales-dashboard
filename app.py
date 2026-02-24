import streamlit as st
from src.data_processing import load_sales_data, calculate_kpis
from src.forecasting import forecast_revenue
from src.report_generator import generate_pdf

st.set_page_config(page_title="Sales Intelligence Dashboard", layout="wide")

st.title("📊 Sales Intelligence Dashboard")

# Load data
df = load_sales_data("data/sales.csv")
kpis = calculate_kpis(df)

# KPI Section
c1, c2, c3 = st.columns(3)
c1.metric("Total Revenue", f"₹{kpis['total_revenue']:,.0f}")
c2.metric("Total Orders", kpis['total_orders'])
c3.metric("Avg Order Value", f"₹{kpis['avg_order_value']:,.0f}")

st.divider()

# Charts
st.subheader("Revenue by Region")
st.bar_chart(kpis['revenue_by_region'])

st.subheader("Revenue by Category")
st.bar_chart(kpis['revenue_by_category'])

st.divider()

# Forecast
st.subheader("📈 30-Day Revenue Forecast")
forecast = forecast_revenue(df)
st.line_chart(forecast.set_index('ds'))

st.divider()

# PDF Button
if st.button("📄 Generate Executive Report"):
    file = generate_pdf(kpis)
    st.success(f"Report generated: {file}")