# TODO: start by defining a `portfolio` using a dict!
portfolio = {
  "AAPL": {
    "volume": 10,
    "strike": 154.12
  },
  "GOOG": {
    "volume": 2,
    "strike": 812.56
  },
  "TSLA": {
    "volume": 12,
    "strike": 342.12
  },
  "META": {
    "volume": 18,
    "strike": 209.0
  }
}

print(portfolio['TSLA']['volume'])
print(portfolio['GOOG']['strike'])

market = {
  "AAPL":  198.84,
  "GOOG": 1217.93,
  "TSLA":  267.66,
  "META":    179.06
}

#calculate pnl
total_pnl = 0

for symbol, data in portfolio.items():
    volume = data["volume"]
    strike = data["strike"]
    market_price = market[symbol]
    
    pnl = (market_price - strike) * volume
    total_pnl += pnl

print(round(total_pnl, 2))

#optional API 
import requests

symbols = ",".join(portfolio.keys())
url = f"https://iex.lewagon.com/stable/tops/last?symbols={symbols}"

real_time_market = requests.get(url).json()

portfolio["AMZN"] = {
  "volume": 10,
  "strike": 1812.11
}





