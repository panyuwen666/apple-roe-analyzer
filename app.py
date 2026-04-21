import streamlit as st
import pandas as pd

st.title("Apple ROE Trend Analyzer")
df = pd.read_csv("aapl_roe.csv")

st.subheader("Data Preview")
st.dataframe(df)

st.subheader("ROE Trend Chart")
st.line_chart(df, x="fyear", y="roe")

st.subheader("Key ROE Statistics")
st.write("Latest ROE:", round(df["roe"].iloc[-1], 2))
st.write("Average ROE:", round(df["roe"].mean(), 2))
st.write("Highest ROE:", round(df["roe"].max(), 2))
st.write("Lowest ROE:", round(df["roe"].min(), 2))