# app.py
import streamlit as st
import requests

st.title("Real-Time Financial Insights Bot")

symbol = st.text_input("Enter stock symbol (e.g., AAPL, TSLA):", "AAPL")

if st.button("Get Stock Price"):
    data = requests.get(f"http://127.0.0.1:8000/stock/{symbol}").json()
    st.write(data)

if st.button("Get Today's Market Summary"):
    news = requests.get("http://127.0.0.1:8000/news/summary").json()
    st.write(news["summary"])

#to run: streamlit run app.py