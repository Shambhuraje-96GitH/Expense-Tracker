import yfinance as yf


def get_stock_data(ticker):
    try:
        if not ticker or not ticker.strip():
            return None

        stock = yf.Ticker(ticker.strip().upper())
        return stock.history(period="1mo")
    except Exception:
        return None
