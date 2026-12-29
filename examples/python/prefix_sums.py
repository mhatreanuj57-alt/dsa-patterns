from itertools import accumulate


def prefix_sums(a):
    return list(accumulate(a, initial=0))


if __name__ == "__main__":
    assert prefix_sums([2, -1, 4]) == [0, 2, 1, 5]
