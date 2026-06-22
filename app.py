"""
E-Commerce Sales & Inventory Analytics Dashboard
Author: Kalava Vyshnavi

A Streamlit dashboard that analyzes e-commerce order data to surface
revenue trends, top-performing products, category-wise performance,
and low-stock inventory alerts.
"""

import pandas as pd
import streamlit as st

st.set_page_config(page_title="E-Commerce Analytics Dashboard", layout="wide")

# ---------- Load data ----------
@st.cache_data
def load_data():
    sales = pd.read_csv("data/sales_data.csv", parse_dates=["date"])
    stock = pd.read_csv("data/stock_data.csv")
    return sales, stock

sales_df, stock_df = load_data()

st.title("📦 E-Commerce Sales & Inventory Analytics Dashboard")
st.caption("Analyzing order history and live stock levels to support inventory decisions")

# ---------- Sidebar filters ----------
st.sidebar.header("Filters")

categories = sorted(sales_df["category"].unique())
selected_categories = st.sidebar.multiselect(
    "Category", options=categories, default=categories
)

min_date, max_date = sales_df["date"].min(), sales_df["date"].max()
date_range = st.sidebar.date_input(
    "Date range", value=(min_date, max_date), min_value=min_date, max_value=max_date
)

# Apply filters
filtered = sales_df[sales_df["category"].isin(selected_categories)]
if isinstance(date_range, tuple) and len(date_range) == 2:
    start, end = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
    filtered = filtered[(filtered["date"] >= start) & (filtered["date"] <= end)]

# ---------- KPI row ----------
total_revenue = filtered["revenue"].sum()
total_orders = filtered["order_id"].nunique()
total_units = filtered["quantity"].sum()
low_stock_count = (stock_df["stock_remaining"] < stock_df["reorder_level"]).sum()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Units Sold", f"{total_units:,}")
col4.metric("Low Stock Alerts", low_stock_count, delta_color="inverse")

st.divider()

# ---------- Revenue trend ----------
st.subheader("Revenue Trend Over Time")
daily_revenue = filtered.groupby("date")["revenue"].sum().reset_index()
st.line_chart(daily_revenue.set_index("date"))

# ---------- Top products & category split ----------
left, right = st.columns(2)

with left:
    st.subheader("Top 10 Products by Revenue")
    top_products = (
        filtered.groupby("product_name")["revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )
    st.bar_chart(top_products)

with right:
    st.subheader("Revenue Share by Category")
    category_revenue = filtered.groupby("category")["revenue"].sum().sort_values(ascending=False)
    st.bar_chart(category_revenue)

st.divider()

# ---------- Low stock table ----------
st.subheader("⚠️ Low Stock Inventory Alerts")
low_stock = stock_df[stock_df["stock_remaining"] < stock_df["reorder_level"]].sort_values(
    "stock_remaining"
)
if low_stock.empty:
    st.success("All products are above their reorder level.")
else:
    st.dataframe(
        low_stock[["category", "product_name", "stock_remaining", "reorder_level"]],
        use_container_width=True,
        hide_index=True,
    )

st.divider()

# ---------- Raw data (optional expand) ----------
with st.expander("View filtered raw order data"):
    st.dataframe(filtered.sort_values("date", ascending=False), use_container_width=True, hide_index=True)
