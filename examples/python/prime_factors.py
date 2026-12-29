def prime_factors(a):
    if a < 1:
        raise ValueError("Expected positive input")
    out = []
    d = 2
    while d*d <= a:
        while a % d == 0:
            out.append(d)
            a //= d
        d += 1
    if a > 1:
        out.append(a)
    return out


if __name__ == "__main__":
    assert prime_factors(60) == [2, 2, 3, 5]
