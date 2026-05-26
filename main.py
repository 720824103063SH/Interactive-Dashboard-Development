import streamlit as st
import pandas as pd
import plotly.express as px

# Load Dataset
data = pd.read_csv("sales_data.csv")

# Dashboard Title
st.title("Interactive Sales Dashboard")

# Sidebar Filter
region = st.sidebar.selectbox(
    "Select Region",
    data["Region"].unique()
)

filtered_data = data[data["Region"] == region]

# KPI Metrics
total_sales = filtered_data["Sales"].sum()
total_profit = filtered_data["Profit"].sum()

col1, col2 = st.columns(2)

col1.metric("Total Sales", f"₹{total_sales}")
col2.metric("Total Profit", f"₹{total_profit}")

# Sales Trend Chart
fig1 = px.line(
    filtered_data,
    x="Date",
    y="Sales",
    title="Sales Trend"
)

st.plotly_chart(fig1)

# Category-wise Sales
fig2 = px.bar(
    filtered_data,
    x="Category",
    y="Sales",
    color="Category",
    title="Category Sales"
)

st.plotly_chart(fig2)

# Profit Distribution
fig3 = px.pie(
    filtered_data,
    names="Category",
    values="Profit",
    title="Profit Distribution"
)

st.plotly_chart(fig3)

# Show Data Table
st.subheader("Dataset Preview")
st.dataframe(filtered_data)
