from itertools import accumulate


def suffix_sums(a):
    return list(accumulate(reversed(a)))[::-1]


if __name__ == "__main__":
    assert suffix_sums([1, 2, 3]) == [6, 5, 3]
