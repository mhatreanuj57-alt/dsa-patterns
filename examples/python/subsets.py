def subsets(a):
    out = [[]]
    for x in a:
        out += [s + [x] for s in out]
    return out


if __name__ == "__main__":
    assert subsets([1, 2]) == [[], [1], [2], [1, 2]]
