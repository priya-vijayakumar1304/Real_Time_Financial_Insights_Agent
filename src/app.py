import streamlit as st
import pandas as pd
from datetime import datetime

# Import from your project modules
from src.stock_data.stock_data import get_stock_price
from src.news_ingestion.news_ingestion import fetch_rss_feeds, store_in_vector_db
from src.rag.rag_qa import create_financial_rag
from src.portfolio_agent.portfolio_agent import PortfolioManager
from src.config.settings import DEFAULT_SYMBOLS, VECTOR_DB_PATH
from langchain_chroma import Chroma
from langchain_huggingface.embeddings import HuggingFaceEmbeddings

from src.utils.logging_utils import logger


# ---------------------------
# Streamlit Page Config
# ---------------------------
st.set_page_config(
    page_title="Real-Time Financial Insights",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Real-Time Financial Insights Dashboard")
st.markdown("This dashboard provides **live stock updates**, **financial news summaries**, and **RAG-powered Q&A**.")

# ---------------------------
# Initialize Portfolio Manager
# ---------------------------
portfolio = PortfolioManager()


# ---------------------------
# Sidebar for Navigation
# ---------------------------
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Live Stock Prices", "Financial News", "Ask AI", "Portfolio Alerts"])

st.sidebar.markdown("---")
st.sidebar.info("Developed with LangChain, Groq, ChromaDB, Alpha Vantage, and RSS feeds.")


# ---------------------------
# 1. Live Stock Prices
# ---------------------------
if page == "Live Stock Prices":
    st.header("Live Stock Prices")

    # Default symbols loaded from settings.py
    selected_symbols = st.multiselect("Select Stock Symbols", DEFAULT_SYMBOLS, default=["AAPL", "TSLA"])

    if st.button("Fetch Live Prices"):
        st.write("Fetching latest data...")
        results = []

        for symbol in selected_symbols:
            data = get_stock_price(symbol)
            if "price" in data:
                results.append(data)
                logger.info(f"Fetched stock data: {data}")
            else:
                st.error(f"Error fetching data for {symbol}: {data.get('error', 'Unknown error')}")
                logger.error(f"Error fetching stock data for {symbol}: {data}")

        if results:
            df = pd.DataFrame(results)
            st.dataframe(df, use_container_width=True)
            st.success("Live stock prices updated!")


# ---------------------------
# 2. Financial News
# ---------------------------
elif page == "Financial News":
    st.header("📰 Financial News Summaries")

    if st.button("Fetch Latest News"):
        st.write("Fetching news from RSS feeds...")
        articles = fetch_rss_feeds()

        if articles:
            st.success(f"Fetched {len(articles)} articles.")

            # Store in ChromaDB
            db = store_in_vector_db(articles)
            logger.info("Financial news stored in ChromaDB.")

            # Display top 5 news
            for article in articles[:5]:
                with st.expander(article["title"]):
                    st.write(article["summary"])
        else:
            st.warning("No articles found. Try again later.")


# ---------------------------
# 3. Ask AI (RAG)
# ---------------------------
elif page == "Ask AI":
    st.header("🤖 Ask AI about Financial Markets")

    # Load ChromaDB
    try:
        db = Chroma(
            collection_name="financial_news",
            embedding_function=HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2"),
            persist_directory=VECTOR_DB_PATH
        )
    except Exception as e:
        st.error("Error loading ChromaDB. Fetch news first!")
        logger.error(f"ChromaDB load error: {e}")
        db = None

    if db:
        qa = create_financial_rag(db)
        user_question = st.text_input("Enter your question:")
        if st.button("Get Answer") and user_question.strip():
            logger.info(f"User asked: {user_question}")
            answer = qa.run(user_question)
            st.write("### AI Answer")
            st.write(answer)
            logger.info(f"AI Answer: {answer}")


# ---------------------------
# 4. Portfolio Alerts
# ---------------------------
elif page == "Portfolio Alerts":
    st.header("🔔 Portfolio Alerts")

    symbol = st.text_input("Stock Symbol", value="AAPL")
    threshold = st.number_input("Alert Threshold (%)", value=5.0, step=0.5)

    if st.button("Add to Watchlist"):
        portfolio.add_stock(symbol, threshold)
        st.success(f"Added {symbol} with {threshold}% threshold to watchlist.")
        logger.info(f"Added {symbol} to watchlist with threshold {threshold}%")

    if st.button("Check Alerts"):
        alerts = portfolio.check_alerts(get_stock_price)
        if alerts:
            for alert in alerts:
                st.warning(alert)
                logger.warning(alert)
        else:
            st.info("No alerts triggered at this time.")


# ---------------------------
# Footer
# ---------------------------
st.markdown("---")
st.caption(f"© {datetime.now().year} Real-Time Financial Insights Agent | Built with ❤️ by Priya")
