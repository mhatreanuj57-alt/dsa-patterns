def rotate_clockwise(a):
    return [list(col) for col in zip(*a[::-1], strict=True)]


if __name__ == "__main__":
    assert rotate_clockwise([[1, 2], [3, 4]]) == [[3, 1], [4, 2]]
