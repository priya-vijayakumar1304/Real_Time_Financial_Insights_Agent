import pytest
from src.news_ingestion.news_ingestion import fetch_rss_feeds, store_in_vector_db
from langchain_chroma import Chroma

# Test fetching RSS feeds
def test_fetch_rss_feeds():
    articles = fetch_rss_feeds()
    # Check that we got a list
    assert isinstance(articles, list)
    # Each article should have title and summary
    if articles:
        assert "title" in articles[0]
        assert "summary" in articles[0]

# Test storing articles in ChromaDB
def test_store_in_vector_db(tmp_path):
    # Create dummy articles
    articles = [
        {"title": "Test Article 1", "summary": "Summary 1"},
        {"title": "Test Article 2", "summary": "Summary 2"}
    ]
    # Use a temporary directory for vectorstore
    db_path = tmp_path / "vectorstore"
    db = store_in_vector_db(articles, persist_dir=tmp_path)
    
    # Check that the returned object is a Chroma instance
    assert isinstance(db, Chroma)

    # Check that the number of documents stored matches input
    stored_docs = db._collection.count()
    assert stored_docs == len(articles)

# Optional: Test the similarity search
def test_similarity_search(tmp_path):
    articles = [
        {"title": "Apple stock rises", "summary": "Apple stock price went up."},
        {"title": "Tesla news", "summary": "Tesla announces new model."}
    ]
    db = store_in_vector_db(articles, persist_dir=tmp_path)
    results = db.similarity_search("Apple stock", k=1)
    assert len(results) == 1
    assert "Apple" in results[0].page_content or "apple" in results[0].page_content.lower()
