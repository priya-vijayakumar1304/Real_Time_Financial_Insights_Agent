from dotenv import load_dotenv
import os
load_dotenv()

ALPHA_VANTAGE_API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
VECTOR_DB_PATH = os.getenv("VECTOR_DB_PATH")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
DEFAULT_SYMBOLS = ["AAPL", "TSLA", "MSFT", "BTC-USD"]