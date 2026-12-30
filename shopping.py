def total_price(prices):
    total = 0
    for i in range(1, len(prices)):
        # BUG: starts at 1, so the first price is never added
        total += prices[i]
    return total
def average(prices):
    return total_price(prices) / len(prices)
