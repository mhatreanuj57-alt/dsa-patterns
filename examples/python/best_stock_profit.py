def best_stock_profit(a):
    low = float("inf")
    best = 0
    for price in a:
        low = min(low, price)
        best = max(best, price - low)
    return best


if __name__ == "__main__":
    assert best_stock_profit([7, 1, 5, 3, 6]) == 5
