import os
import shutil
import pytest
from src.rag.rag_qa import create_financial_rag
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings
from src.config.settings import VECTOR_DB_PATH

# --- Fixtures ---
@pytest.fixture(scope="module")
def mock_vectorstore():
    """Fixture to create a mock Chroma vectorstore with sample data."""
    if os.path.exists(VECTOR_DB_PATH):
        shutil.rmtree(VECTOR_DB_PATH)
    os.makedirs(VECTOR_DB_PATH, exist_ok=True)

    # Create a Chroma vector store with some dummy financial news
    texts = [
        "Apple announced record quarterly earnings and stock rose by 5%.",
        "Tesla opened a new Gigafactory in Texas.",
        "Microsoft unveiled new AI features for Azure."
    ]
    embeddings = OpenAIEmbeddings()
    db = Chroma(collection_name="financial_news", embedding_function=embeddings, persist_directory=VECTOR_DB_PATH)
    db.add_texts(texts)
    db.persist()
    return db


# --- Tests ---
def test_create_financial_rag(mock_vectorstore):
    """Test that the RAG pipeline can be created successfully."""
    qa = create_financial_rag(mock_vectorstore)
    assert qa is not None, "RAG pipeline should be created successfully"


def test_rag_qa_answer(mock_vectorstore):
    """Test that RAG pipeline returns a meaningful answer."""
    qa = create_financial_rag(mock_vectorstore)
    query = "What did Tesla recently announce?"
    response = qa.run(query)
    assert isinstance(response, str), "RAG should return a string response"
    assert "Tesla" in response or "Gigafactory" in response, "Response should mention Tesla or Gigafactory"
