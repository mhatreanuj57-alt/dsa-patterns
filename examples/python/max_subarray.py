def max_subarray(a):
    best = running = a[0]
    for x in a[1:]:
        running = max(x, running + x)
        best = max(best, running)
    return best


if __name__ == "__main__":
    assert max_subarray([-3, 5, -1, 3]) == 7
