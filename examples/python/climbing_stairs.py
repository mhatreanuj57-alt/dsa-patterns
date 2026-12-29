def climbing_stairs(a):
    x, y = 1, 1
    for _ in range(a):
        x, y = y, x + y
    return x


if __name__ == "__main__":
    assert climbing_stairs(5) == 8
