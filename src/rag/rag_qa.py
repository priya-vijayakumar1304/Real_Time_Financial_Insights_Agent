from langchain.chains import RetrievalQA
from langchain_groq import ChatGroq
from src.config.settings import GROQ_API_KEY

def create_financial_rag(db):
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0, api_key=GROQ_API_KEY)
    retriever = db.as_retriever(search_kwargs={"k": 3})
    qa = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)
    return qa
