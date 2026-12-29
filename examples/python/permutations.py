def permutations(a):
    if not a:
        return [[]]
    return [[x] + p for i, x in enumerate(a) for p in permutations(a[:i] + a[i+1:])]


if __name__ == "__main__":
    assert permutations([1, 2]) == [[1, 2], [2, 1]]
