# main.py
from fastapi import FastAPI
from stock_data import get_stock_price
from news_ingestion import fetch_rss_feeds, store_in_vector_db
from rag_qa import create_financial_rag

app = FastAPI()

@app.get("/stock/{symbol}")
def stock_price(symbol: str):
    return get_stock_price(symbol)

@app.get("/news/summary")
def news_summary():
    articles = fetch_rss_feeds()
    db = store_in_vector_db(articles)
    qa = create_financial_rag(db)
    return {"summary": qa.run("Summarize today's top financial news.")}

#to run the backend: uvicorn main:app --reload
#from portfolio_agent import PortfolioManager