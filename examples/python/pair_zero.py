def pair_zero(a):
    seen = set()
    for x in a:
        if -x in seen:
            return (-x, x)
        seen.add(x)
    return None


if __name__ == "__main__":
    assert pair_zero([2, 1, -2]) == (2, -2)
