

import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# -------------------------------
# 1. PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="Retail Sales Analytics",
    page_icon="📊",
    layout="wide"
)

# -------------------------------
# 2. LOAD DATABASE
# -------------------------------

@st.cache_data
def load_data():

    conn = sqlite3.connect("sales.db")

    df = pd.read_sql_query(
        "SELECT * FROM sales", conn
    )

    conn.close()

    df["order_date"] = pd.to_datetime(
        df["order_date"]
    )

    return df


df = load_data()

# -------------------------------
# 3. DASHBOARD TITLE
# -------------------------------

st.title("📊 Retail Sales Analytics Dashboard")

st.caption(
    "Advanced Business Intelligence and Sales Analysis"
)

# -------------------------------
# 4. SIDEBAR FILTERS
# -------------------------------

st.sidebar.header("Dashboard Filters")

regions = ["All"] + sorted(
    df["region"].unique().tolist()
)

selected_region = st.sidebar.selectbox(
    "Select Region", regions
)

products = ["All"] + sorted(
    df["product"].unique().tolist()
)

selected_product = st.sidebar.selectbox(
    "Select Product", products
)

start_date, end_date = st.sidebar.date_input(
    "Select Date Range",
    value=(
        df["order_date"].min().date(),
        df["order_date"].max().date()
    ),
    min_value=df["order_date"].min().date(),
    max_value=df["order_date"].max().date()
)

# -------------------------------
# 5. APPLY FILTERS
# -------------------------------

filtered_df = df.copy()

if selected_region != "All":

    filtered_df = filtered_df[
        filtered_df["region"] == selected_region
    ]

if selected_product != "All":

    filtered_df = filtered_df[
        filtered_df["product"] == selected_product
    ]

filtered_df = filtered_df[
    (filtered_df["order_date"].dt.date >= start_date) &
    (filtered_df["order_date"].dt.date <= end_date)
]

# -------------------------------
# 6. KEY PERFORMANCE INDICATORS
# -------------------------------

st.subheader("Business Performance")

total_revenue = filtered_df["revenue"].sum()

total_profit = filtered_df["profit"].sum()

total_orders = len(filtered_df)

average_order = (
    total_revenue / total_orders
    if total_orders > 0 else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"₹{total_revenue:,.0f}"
)

col2.metric(
    "Total Profit",
    f"₹{total_profit:,.0f}"
)

col3.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col4.metric(
    "Average Order Value",
    f"₹{average_order:,.0f}"
)

st.divider()

# -------------------------------
# 7. MONTHLY REVENUE
# -------------------------------

st.subheader("Monthly Revenue Analysis")

monthly = (
    filtered_df.groupby(
        filtered_df["order_date"].dt.to_period("M")
    ).agg(
        Revenue=("revenue", "sum"),
        Profit=("profit", "sum")
    ).reset_index()
)

monthly["Month"] = monthly["order_date"].astype(str)

fig1 = px.line(
    monthly,
    x="Month",
    y="Revenue",
    markers=True,
    title="Monthly Revenue Trend"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# -------------------------------
# 8. MONTHLY PROFIT
# -------------------------------

st.subheader("Monthly Profit Analysis")

fig2 = px.bar(
    monthly,
    x="Month",
    y="Profit",
    title="Monthly Profit Comparison"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# -------------------------------
# 9. TOP 5 PRODUCTS
# -------------------------------

st.subheader("Top 5 Products by Revenue")

top_products = (
    filtered_df.groupby("product")["revenue"]
    .sum()
    .reset_index()
    .sort_values(
        "revenue", ascending=False
    )
    .head(5)
)

fig3 = px.bar(
    top_products,
    x="product",
    y="revenue",
    title="Top 5 Revenue Generating Products",
    text_auto=True
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# -------------------------------
# 10. REGION-WISE PROFIT
# -------------------------------

st.subheader("Region-wise Profit Analysis")

region_profit = (
    filtered_df.groupby("region")["profit"]
    .sum()
    .reset_index()
    .sort_values(
        "profit", ascending=False
    )
)

fig4 = px.bar(
    region_profit,
    x="region",
    y="profit",
    title="Profit by Region"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

if not region_profit.empty:

    best_region = region_profit.iloc[0]

    st.success(
        f"Highest Profit Region: "
        f"{best_region['region']} "
        f"(₹{best_region['profit']:,.0f})"
    )

# -------------------------------
# 11. SALES TRANSACTION TABLE
# -------------------------------

st.subheader("Sales Transaction Details")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# -------------------------------
# 12. DOWNLOAD REPORT
# -------------------------------

csv = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="📥 Download Sales Report",
    data=csv,
    file_name="retail_sales_report.csv",
    mime="text/csv"
)

st.success(
    "Advanced Sales Dashboard Loaded Successfully!"
)

