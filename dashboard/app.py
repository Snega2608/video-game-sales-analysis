import streamlit as st
import pandas as pd
import sqlite3

# Page config
st.set_page_config(page_title="Video Game Sales Dashboard", layout="wide")

st.title("🎮 Video Game Sales Dashboard")

# Connect to SQLite
conn = sqlite3.connect("database/vgsales.db")
df = pd.read_sql("SELECT * FROM video_games_sales;", conn)
conn.close()

# Dataset preview
st.subheader("Dataset Preview")
st.dataframe(df.head())

# Sidebar filters
st.sidebar.header("Filters")

selected_genre = st.sidebar.multiselect(
    "Select Genre",
    options=df["Genre"].dropna().unique(),
    default=df["Genre"].dropna().unique()
)

filtered_df = df[df["Genre"].isin(selected_genre)]

# Top games chart
st.subheader("Top 10 Games by Global Sales")
top_games = (
    filtered_df.groupby("Name")["Global_Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(top_games)

# Genre sales chart
st.subheader("Sales by Genre")
genre_sales = (
    filtered_df.groupby("Genre")["Global_Sales"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(genre_sales)

# Sales over time
st.subheader("Sales Over Time")
yearly_sales = (
    filtered_df.groupby("Year_of_Release")["Global_Sales"]
    .sum()
    .dropna()
)

st.line_chart(yearly_sales)
