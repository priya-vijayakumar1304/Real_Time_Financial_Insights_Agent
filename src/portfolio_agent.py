class PortfolioManager:
    def __init__(self):
        self.watchlist = {}

    def add_stock(self, symbol, threshold=5.0):
        self.watchlist[symbol] = threshold

    def check_alerts(self, get_price_func):
        alerts = []
        for symbol, threshold in self.watchlist.items():
            data = get_price_func(symbol)
            if "price" in data:
                change = abs(data["price"] - data.get("previous_price", data["price"])) / data["price"] * 100
                if change > threshold:
                    alerts.append(f"{symbol} price change alert! Current price: {data['price']}")
        return alerts