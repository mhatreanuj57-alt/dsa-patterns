def gcd_pair(a):
    x, y = a
    while y:
        x, y = y, x % y
    return abs(x)


if __name__ == "__main__":
    assert gcd_pair((54, 24)) == 6
