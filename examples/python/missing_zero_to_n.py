def missing_zero_to_n(a):
    n = len(a)
    return n * (n + 1) // 2 - sum(a)


if __name__ == "__main__":
    assert missing_zero_to_n([3, 0, 1]) == 2
