def longest_distinct_window(a):
    last = {}
    left = best = 0
    for i, x in enumerate(a):
        left = max(left, last.get(x, -1) + 1)
        last[x] = i
        best = max(best, i - left + 1)
    return best


if __name__ == "__main__":
    assert longest_distinct_window("abba") == 2
