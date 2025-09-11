from fastapi import FastAPI
from src.stock_data.stock_data import get_stock_price
from src.news_ingestion.news_ingestion import fetch_rss_feeds, store_in_vector_db
from src.rag.rag_qa import create_financial_rag

app = FastAPI()

@app.get("/")  # Root endpoint
def read_root():
    return {"message": "Hello World"}

# Example health check
@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/stock/{symbol}")
def stock_price(symbol: str):
    return get_stock_price(symbol)

@app.get("/news/summary")
def news_summary():
    articles = fetch_rss_feeds()
    db = store_in_vector_db(articles)
    qa = create_financial_rag(db)
    return {"summary": qa.invoke({"query": "Summarize today's top financial news."})}
