import streamlit as st
import pandas as pd

st.title("📊 Product Profitability Dashboard")

# Load data
df = pd.read_csv("Nassau Candy Distributor.csv")

# Convert dates
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)
df['Ship Date'] = pd.to_datetime(df['Ship Date'], dayfirst=True)

# Create KPIs
df['Delivery Time'] = (df['Ship Date'] - df['Order Date']).dt.days
df['Profit Margin'] = df['Gross Profit'] / df['Sales']
df['Profit per Unit'] = df['Gross Profit'] / df['Units']

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("💰 Top 10 Profitable Products")

top_products = df.groupby('Product Name')['Gross Profit'].sum().sort_values(ascending=False).head(10)

st.bar_chart(top_products)

st.subheader("⚠️ Least Profitable Products")

worst_products = df.groupby('Product Name')['Gross Profit'].sum().sort_values().head(10)

st.bar_chart(worst_products)

st.subheader("🏭 Division Performance")

division = df.groupby('Division')[['Sales','Gross Profit']].sum()

st.bar_chart(division)

st.subheader("📈 Top Efficient Products (Margin)")

margin = df.groupby('Product Name')['Profit Margin'].mean().sort_values(ascending=False).head(10)

st.bar_chart(margin)
