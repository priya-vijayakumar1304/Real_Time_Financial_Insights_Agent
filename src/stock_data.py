import requests
import os

ALPHA_VANTAGE_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")

def get_stock_price(symbol="AAPL"):
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={symbol}&interval=1min&apikey={ALPHA_VANTAGE_KEY}"
    response = requests.get(url)
    data = response.json()
    
    try:
        latest_time = list(data['Time Series (1min)'].keys())[0]
        price = data['Time Series (1min)'][latest_time]['1. open']
        return {"symbol": symbol, "price": float(price), "time": latest_time}
    except:
        return {"error": "Unable to fetch data"}