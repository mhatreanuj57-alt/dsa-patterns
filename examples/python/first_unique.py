from collections import Counter


def first_unique(a):
    counts = Counter(a)
    return next((x for x in a if counts[x] == 1), None)


if __name__ == "__main__":
    assert first_unique([2, 3, 2]) == 3
