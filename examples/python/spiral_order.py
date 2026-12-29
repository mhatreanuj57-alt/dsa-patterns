def spiral_order(a):
    rows = [list(r) for r in a]
    out = []
    while rows:
        out.extend(rows.pop(0))
        rows = [list(c) for c in zip(*rows)][::-1]
    return out


if __name__ == "__main__":
    assert spiral_order([[1, 2], [3, 4]]) == [1, 2, 4, 3]
