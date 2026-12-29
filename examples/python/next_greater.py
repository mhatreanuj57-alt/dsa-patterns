def next_greater(a):
    out = [None] * len(a)
    stack = []
    for i, x in enumerate(a):
        while stack and a[stack[-1]] < x:
            out[stack.pop()] = x
        stack.append(i)
    return out


if __name__ == "__main__":
    assert next_greater([3, 1, 2, 4]) == [4, 2, 4, None]
