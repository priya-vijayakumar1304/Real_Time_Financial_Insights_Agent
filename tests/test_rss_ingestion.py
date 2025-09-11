import os
import shutil
import pytest
from src.news_ingestion.rss_ingestor import fetch_rss_feeds, store_in_vector_db
from src.config.settings import VECTOR_DB_PATH
from langchain.vectorstores import Chroma


@pytest.fixture(scope="module")
def clean_vectorstore():
    """Fixture to ensure a clean vector store before tests"""
    if os.path.exists(VECTOR_DB_PATH):
        shutil.rmtree(VECTOR_DB_PATH)
    os.makedirs(VECTOR_DB_PATH, exist_ok=True)
    yield
    shutil.rmtree(VECTOR_DB_PATH)


def test_fetch_rss_feeds():
    """Test that RSS feed fetching returns a list of articles."""
    articles = fetch_rss_feeds()
    assert isinstance(articles, list), "fetch_rss_feeds should return a list"
    assert len(articles) > 0, "fetch_rss_feeds should return at least one article"
    assert "title" in articles[0] and "summary" in articles[0], \
        "Each article should have a title and summary"


def test_store_in_vector_db(clean_vectorstore):
    """Test storing articles in ChromaDB and verify persistence."""
    sample_articles = [
        {"title": "Apple hits new high", "summary": "Apple stock rose by 3% today."},
        {"title": "Tesla expands factory", "summary": "Tesla announced a new plant in Texas."}
    ]

    db = store_in_vector_db(sample_articles)
    assert isinstance(db, Chroma), "store_in_vector_db should return a Chroma instance"

    # Verify that embeddings were stored
    results = db.similarity_search("Apple stock", k=1)
    assert len(results) > 0, "ChromaDB should return search results"
    assert "Apple" in results[0].page_content, "Search result should contain relevant content"
