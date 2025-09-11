import feedparser
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings
from src.config.settings import VECTOR_DB_PATH

def fetch_rss_feeds():
    urls = [
        "https://feeds.finance.yahoo.com/rss/2.0/headline?s=AAPL,TSLA,MSFT",
        "https://www.marketwatch.com/rss/topstories",
    ]
    articles = []
    for url in urls:
        feed = feedparser.parse(url)
        for entry in feed.entries:
            articles.append({"title": entry.title, "summary": entry.summary})
    return articles

def store_in_vector_db(articles):
    texts = [f"{a['title']} - {a['summary']}" for a in articles]
    embeddings = OpenAIEmbeddings()
    db = Chroma(collection_name="financial_news", embedding_function=embeddings, persist_directory=VECTOR_DB_PATH)
    db.add_texts(texts)
    db.persist()
    return db
