from itertools import groupby


def longest_run(a):
    return max((sum(1 for _ in g) for _, g in groupby(a)), default=0)


if __name__ == "__main__":
    assert longest_run([1, 1, 2, 2, 2]) == 3
