# tests/test_portfolio_agent.py
from src.portfolio_agent.portfolio_agent import PortfolioManager

def fake_price_func(symbol):
    return {"symbol": symbol, "price": 100.0, "previous_price": 90.0}

def test_portfolio_alert():
    pm = PortfolioManager()
    pm.add_stock("AAPL", threshold=5.0)
    alerts = pm.check_alerts(fake_price_func)
    assert len(alerts) > 0
    assert "AAPL" in alerts[0]
