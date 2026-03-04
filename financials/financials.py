
import math
# TODO: 1st exercise: Define the `forward_price` function
def forward_price (spot:float, interest_rate:float, time:float):
    forward_price = spot * math.exp(interest_rate * time)
    return round(forward_price, 2)
    
# TODO: 2nd exercise: Define the `short_pnl` function
def short_pnl(positions: list, mtm: list) -> float:
    total_pnl = 0
    
    for i in range(len(positions)):
        total_pnl += positions[i] - mtm[i]
    
    return total_pnl