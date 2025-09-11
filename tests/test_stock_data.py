from src.stock_data.stock_data import get_stock_price

def test_get_stock_price():
    data = get_stock_price("AAPL")
    assert "symbol" in data