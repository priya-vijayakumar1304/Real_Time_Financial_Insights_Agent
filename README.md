# Real Time Financial Insights Agent

## Essence of this Project:

A conversational Agent that fetches live stock prices, crypto data, and market news, providing users with actionable financial insights and trend analysis — in real-time.

This project is an end-to-end showcase of Generative AI + Agentic AI in action.

## 1. Core Features:

    1. Real-time Stock Prices - Fetch live stock data (e.g., AAPL, TSLA, NIFTY, BTC)
    2. Financial News Summarization - Ingest live RSS feeds & summarize with RAG
    3. Portfolio Tracking - Track a list of tickers & notify users about changes
    4. Natural Language Q&A - “What’s happening with Tesla today?” → Context-aware response

## 2. High-Level Architecture

```text


                ┌───────────────────────┐
                │   User Interface      │
                │     (Streamlit)       │
                └──────────┬────────────┘
                           │
                ┌──────────▼──────────────┐
                │   FastAPI Backend       │
                │(LangChain Orchestration)│
                └──────────┬──────────────┘
                           │
        ┌──────────────────┼──────────────────────┐
        │                  │                      │
┌───────▼───────┐   ┌──────▼────────┐    ┌───────▼─────────┐
│ Live Market   │   │ News & RSS    │    │ Portfolio Mgmt  │
│ Data Fetcher  │   │ Summarizer    │    │ Alerts & Actions│
│(Alpha Vantage)│   │ (RAG + Groq)  │    │ (Agent Logic)   │
└───────────────┘   └───────────────┘    └─────────────────┘
                           │
                           ▼
                    ┌──────────────┐
                    │ Vector DB    │
                    │ (ChromaDB or │
                    │   FAISS)     │
                    └──────────────┘

```

## 3. Folder Structure

```text
Real_Time_Financial_Insights_Agent/
│
├── .env
├── .gitignore
├── README.md
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
│
├── data/                      # Raw and processed data
│   ├── rss_feeds/             # Raw RSS XML files (optional cache)
│   ├── vectorstore/           # Persistent ChromaDB or FAISS data
│   └── logs/                   # Logs for debugging
│
├── notebooks/                  # Jupyter notebooks for experiments
│   └── stockdata.ipynb
│
├── src/                         # Main source code
│   ├── __init__.py
│   │
│   ├── config/                  # Configuration & utility functions
│   │   ├── __init__.py
│   │   └── settings.py          # Load environment variables, constants
│   │
│   ├── stock_data/              # Stock data fetching module
│   │   ├── __init__.py
│   │   └── stock_data.py        # Functions to fetch live stock prices
│   │
│   ├── news_ingestion/          # Financial news ingestion
│   │   ├── __init__.py
│   │   └── rss_ingestor.py      # RSS parsing, storage in Chroma
│   │
│   ├── rag/                      # RAG pipeline
│   │   ├── __init__.py
│   │   └── rag_qa.py            # RAG setup for QA using Groq + Chroma
│   │
│   ├── portfolio/                # Portfolio tracking and alerts
│   │   ├── __init__.py
│   │   └── portfolio_agent.py
│   │
│   ├── api/                      # FastAPI backend
│   │   ├── __init__.py
│   │   └── main.py               # API routes
│   │
│   ├── utils/                    # Utility/helper functions
│   │   ├── __init__.py
│   │   └── logging_utils.py
│   │
│   └── app.py                    # Streamlit frontend
│
└── tests/                        # Unit & integration tests
    ├── __init__.py
    ├── test_stock_data.py
    ├── test_rss_ingestion.py
    └── test_rag.py
---

``` 

## 4. Tech Stack used:

Language Model	- Groq
Orchestration - LangChain
Vector Database	ChromaDB (local)[ps:can try with FAISS (scalable) too]
Data Source for Stocks - Alpha Vantage (free tier)
Data Source for News - RSS feeds (Yahoo Finance, CNBC, MarketWatch)
Backend API - FastAPI
Frontend - Streamlit
Deployment - AWS Free Tier


