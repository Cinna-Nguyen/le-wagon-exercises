
#current pos
aapl = [10, 154.12]
goog = [2, 812.56]
tsla = [12, 342.12]
fb   = [18, 209.0]

portfolio = [aapl, goog, tsla, fb]

market = [198.84, 1217.93, 267.66, 179.06]

total_pnl = 0

for index, position in enumerate(portfolio):
    volume = position[0]
    strike = position[1]
    market_price = market[index]
    
    pnl = (market_price - strike) * volume
    total_pnl += pnl

print(round(total_pnl, 2))
