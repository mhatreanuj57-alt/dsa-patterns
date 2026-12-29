def min_grid_cost(a):
    cost = [float("inf")] * len(a[0])
    cost[0] = 0
    for row in a:
        for j, val in enumerate(row):
            cost[j] = val + min(cost[j], cost[j-1] if j else float("inf"))
    return cost[-1]


if __name__ == "__main__":
    assert min_grid_cost([[1, 3], [2, 1]]) == 4
