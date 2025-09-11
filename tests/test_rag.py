import pytest
from langchain_chroma import Chroma
from langchain_huggingface.embeddings import HuggingFaceEmbeddings
from src.rag.rag_qa import create_financial_rag

@pytest.fixture
def sample_vector_db(tmp_path):
    """
    Fixture to create a temporary ChromaDB vector store
    in a temporary directory using tmp_path.
    """
    # Create temporary directory for vectorstore
    temp_db_path = tmp_path / "vectorstore"
    temp_db_path.mkdir(parents=True, exist_ok=True)

    # Create embeddings instance
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")

    # Initialize Chroma with a temporary directory
    db = Chroma(
        collection_name="test_financial_news",
        embedding_function=embeddings,
        persist_directory=str(temp_db_path),
    )

    # Sample documents to add to the temporary DB
    docs = [
        "Apple released its quarterly earnings report showing strong growth.",
        "Tesla announced a new electric vehicle model for 2025.",
        "Microsoft is investing heavily in AI research.",
    ]

    db.add_texts(docs)

    return db


def test_rag_query(sample_vector_db):
    """
    Test the RAG pipeline by running a query and verifying
    that it returns a non-empty response.
    """
    qa = create_financial_rag(sample_vector_db)

    query = "What did Tesla announce?"
    response = qa.invoke({"query": query})  # Using .invoke() instead of .run()

    # Validate response structure
    assert isinstance(response, dict), "Response should be a dictionary"
    assert "result" in response, "Response should contain 'result' key"
    assert isinstance(response["result"], str), "Result should be a string"
    assert len(response["result"].strip()) > 0, "Result should not be empty"

    print("\nRAG Response:", response["result"])
   
   
''' response = qa.run(query)

    assert isinstance(response, str)
    assert len(response.strip()) > 0
    print("\nRAG Response:", response)'''
