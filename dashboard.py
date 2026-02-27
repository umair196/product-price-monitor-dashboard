# dashboard.py

import streamlit as st
import pandas as pd
import sqlite3
from config import DATABASE_NAME

st.set_page_config(page_title="Price Monitor Dashboard", layout="wide")
st.title("📊 Product Price Monitoring Dashboard with Cheapest Website Detector")

# Connect to database
conn = sqlite3.connect(DATABASE_NAME)

query = """
SELECT p.product_name, p.website, ph.price, ph.date
FROM price_history ph
JOIN products p ON ph.product_id = p.id
ORDER BY ph.date DESC
"""

df = pd.read_sql_query(query, conn)

if df.empty:
    st.warning("No data found. Run scraper first.")
else:
    df["date"] = pd.to_datetime(df["date"])

    # Sidebar filters
    st.sidebar.header("Filters")
    product_filter = st.sidebar.selectbox(
        "Select Product",
        df["product_name"].unique()
    )

    filtered_df = df[df["product_name"] == product_filter]

    # Cheapest website detection
    cheapest_row = filtered_df.loc[filtered_df["price"].idxmin()]
    cheapest_price = cheapest_row["price"]
    cheapest_website = cheapest_row["website"]

    # Latest price per website
    latest_prices = filtered_df.groupby("website").first().reset_index()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Latest Price (Amazon)",
                f"{latest_prices[latest_prices.website=='Amazon']['price'].values[0] if 'Amazon' in latest_prices['website'].values else 'N/A'}")
    col2.metric("Latest Price (Daraz)",
                f"{latest_prices[latest_prices.website=='Daraz']['price'].values[0] if 'Daraz' in latest_prices['website'].values else 'N/A'}")
    col3.metric("Cheapest Price", f"{cheapest_price} ({cheapest_website})")

    # Price difference %
    if len(latest_prices) > 1:
        prices = latest_prices["price"].values
        max_price = max(prices)
        diff_percent = ((max_price - cheapest_price) / max_price) * 100
        col4.metric("Price Difference %", f"{diff_percent:.2f}%")
    else:
        col4.metric("Price Difference %", "N/A")

    # Line chart per website
    st.subheader("📈 Price Trend by Website")
    chart_df = filtered_df.sort_values("date")
    st.line_chart(chart_df.pivot(index="date", columns="website", values="price"))

    # Full price history table
    st.subheader("📋 Full Price History")
    st.dataframe(filtered_df)

conn.close()