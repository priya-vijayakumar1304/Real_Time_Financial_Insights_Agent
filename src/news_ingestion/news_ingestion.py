import feedparser
#from langchain.vectorstores import Chroma
from langchain_chroma import Chroma
from langchain_huggingface.embeddings import HuggingFaceEmbeddings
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

def store_in_vector_db(articles, persist_dir=None):
    if persist_dir is None:
        persist_dir = VECTOR_DB_PATH
    texts = [f"{a['title']} - {a['summary']}" for a in articles]
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")
    db = Chroma(collection_name="financial_news", embedding_function=embeddings, persist_directory=persist_dir)
    db.add_texts(texts)
    return db
