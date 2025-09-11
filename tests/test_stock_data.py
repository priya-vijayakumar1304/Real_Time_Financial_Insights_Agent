import pytest
from src.stock_data.stock_data import get_stock_price

def test_get_stock_price_valid_symbol():
    """Test fetching stock price for a valid symbol"""
    data = get_stock_price("AAPL")
    assert isinstance(data, dict), "Return value should be a dictionary"
    assert "symbol" in data, "Dictionary must contain 'symbol'"
    assert data["symbol"] == "AAPL"
    assert "price" in data, "Dictionary must contain 'price'"
    if "error" not in data:
        assert isinstance(data["price"], float), "'price' should be a float"

def test_get_stock_price_invalid_symbol():
    """Test fetching stock price for an invalid symbol"""
    data = get_stock_price("INVALIDSYM")
    assert isinstance(data, dict)
    assert "error" in data or "price" not in data

def test_get_stock_price_type():
    """Ensure returned data types are correct for valid symbol"""
    data = get_stock_price("MSFT")
    if "error" not in data:
        assert isinstance(data["symbol"], str)
        assert isinstance(data["price"], float)
        assert isinstance(data["time"], str)




'''import os
from src.stock_data.stock_data import get_stock_price

def test_get_stock_price():
    data = get_stock_price("AAPL")
    assert "symbol" in data
'''