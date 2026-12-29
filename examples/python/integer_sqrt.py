def integer_sqrt(a):
    if a < 0:
        raise ValueError("Expected nonnegative input")
    lo, hi = 0, a + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid * mid <= a:
            lo = mid
        else:
            hi = mid
    return lo


if __name__ == "__main__":
    assert integer_sqrt(26) == 5
