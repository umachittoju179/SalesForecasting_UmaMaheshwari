import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Sales Forecasting Dashboard", layout="wide")

st.title("📊 End-to-End Sales Forecasting & Demand Intelligence System")

# Load Data
df = pd.read_csv("cleaned_sales_data.csv")

st.sidebar.header("Filters")

region = st.sidebar.selectbox(
    "Select Region",
    ["All"] + list(df["Region"].unique())
)

if region != "All":
    df = df[df["Region"] == region]

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Sales Summary")

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${df['Sales'].sum():,.2f}")
col2.metric("Average Sales", f"${df['Sales'].mean():,.2f}")
col3.metric("Total Orders", df["Order ID"].nunique())

st.subheader("Sales by Category")

category_sales = df.groupby("Category")["Sales"].sum()

fig, ax = plt.subplots(figsize=(8,5))
category_sales.plot(kind="bar", ax=ax)

ax.set_ylabel("Sales")

st.pyplot(fig)

st.subheader("Monthly Sales Trend")

df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly = df.groupby(df["Order Date"].dt.to_period("M"))["Sales"].sum()

monthly.index = monthly.index.astype(str)

fig, ax = plt.subplots(figsize=(12,5))

ax.plot(monthly.index, monthly.values)

plt.xticks(rotation=90)

st.pyplot(fig)

st.subheader("Top 10 Products")

top_products = (
    df.groupby("Product Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

st.dataframe(top_products)

st.success("Dashboard Loaded Successfully!")