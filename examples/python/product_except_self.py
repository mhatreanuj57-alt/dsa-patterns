def product_except_self(a):
    out = [1] * len(a)
    left = right = 1
    for i, x in enumerate(a):
        out[i] *= left
        left *= x
        out[-1-i] *= right
        right *= a[-1-i]
    return out


if __name__ == "__main__":
    assert product_except_self([2, 0, 4]) == [0, 8, 0]
