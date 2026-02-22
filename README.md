# 📈 Equity News Research Tool

An AI-powered financial research assistant that analyzes multiple equity news articles and answers your questions using a Retrieval-Augmented Generation (RAG) pipeline.

Built with Streamlit, LangChain, FAISS, HuggingFace Embeddings, and Groq LLM.

---

## 🖥️ App Preview

![App Preview](asset.png)

---

## 🚀 Overview

The **Equity News Research Tool** helps investors and analysts quickly extract insights from financial news articles.

Instead of manually reading multiple reports, you can:

- Input up to **3 news article URLs**
- Automatically process and index the content
- Ask natural language questions
- Receive accurate, context-aware answers with source references

This tool is ideal for:

- 📊 Equity research  
- 📈 Stock analysis  
- 📰 Financial news summarization  
- 💡 Quick investment insights  

---

## 🧠 How It Works

The application uses a **Retrieval-Augmented Generation (RAG)** architecture:

1. **URL Ingestion**  
   Articles are loaded using `UnstructuredURLLoader`.

2. **Text Chunking**  
   Content is split into manageable chunks using `RecursiveCharacterTextSplitter`.

3. **Embedding Generation**  
   Each chunk is converted into vector embeddings using  
   `sentence-transformers/all-MiniLM-L6-v2`.

4. **Vector Storage (FAISS)**  
   Embeddings are stored locally in a FAISS vector database.

5. **Semantic Retrieval**  
   The most relevant chunks are retrieved using similarity search.

6. **LLM Response Generation**  
   Retrieved context is passed to Groq’s `llama-3.3-70b-versatile` model to generate an answer.

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit  
- **LLM:** Groq (LLaMA 3.3 70B Versatile)  
- **Embeddings:** HuggingFace Sentence Transformers  
- **Vector Database:** FAISS  
- **Framework:** LangChain  
- **Environment Management:** python-dotenv  

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/equity-news-research-tool.git
cd equity-news-research-tool
```
### 2. Create a Virtual Environment
```bash
python -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows
```
### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
### 4. Configure Environment Variables

Create a .env file in the root directory:
```
GROQ_API_KEY=your_groq_api_key_here
```
### ▶️ Run the Application
```bash
streamlit run main.py
```
The application will open in your browser.

## 🖥️ How to Use

- Enter up to 3 financial news URLs in the sidebar.
- Click “Process URLs” to build the vector index.
- Wait for embeddings to be generated.
- Enter your question in the input field.
- View the AI-generated response along with the article source.

### 💡 Example Questions

- "Summarize KR Choksey's report on Tata Motors."
- "What is the target price mentioned in the article?"
- "What revenue growth is projected over FY23–FY25?"
- "What valuation method is used in the report?"

## 🔍 Key Features

- Multi-article ingestion
- Semantic similarity search
- Context-aware financial answers
- Source attribution
- Fast inference via Groq LLM

## 📌 Limitations

- Optimized for structured news websites
- FAISS index is stored locally (not production-grade persistence)
- Currently limited to 3 URLs

## 🔮 Future Improvements

- Support PDF earnings reports
- Add persistent cloud vector database (Pinecone / Weaviate)
- Add citation formatting
- Deploy on Streamlit Cloud / AWS
- Add conversational memory


## 📜 License

This project is built for educational and research purposes.
