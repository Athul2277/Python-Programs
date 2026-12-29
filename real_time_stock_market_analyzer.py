
import yfinance as yf

ticker = input("Enter stock symbol: ").upper()
stock = yf.Ticker(ticker)
data = stock.history(period="1mo")
if data.empty:
    print("No stock data found")
else:
    print("Latest closing price:", round(data["Close"].iloc[-1], 2))
    print("Highest price:", round(data["High"].max(), 2))
    print("Lowest price:", round(data["Low"].min(), 2))
    print("Average volume:", int(data["Volume"].mean()))
