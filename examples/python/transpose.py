def transpose(a):
    return [list(col) for col in zip(*a, strict=True)]


if __name__ == "__main__":
    assert transpose([[1, 2], [3, 4]]) == [[1, 3], [2, 4]]
