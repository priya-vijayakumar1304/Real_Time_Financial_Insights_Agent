from langchain.chains import RetrievalQA
from langchain.llms import Groq

def create_financial_rag(db):
    llm = Groq(model="llama-3.1-8b-instant", temperature=0)
    retriever = db.as_retriever(search_kwargs={"k": 3})
    qa = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)
    return qa