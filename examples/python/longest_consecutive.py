def longest_consecutive(a):
    values = set(a)
    best = 0
    for x in values:
        if x - 1 in values:
            continue
        end = x
        while end in values:
            end += 1
        best = max(best, end - x)
    return best


if __name__ == "__main__":
    assert longest_consecutive([5, 1, 3, 2, 2]) == 3
