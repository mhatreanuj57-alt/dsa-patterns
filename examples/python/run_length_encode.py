from itertools import groupby


def run_length_encode(a):
    return [(x, sum(1 for _ in g)) for x, g in groupby(a)]


if __name__ == "__main__":
    assert run_length_encode("aab") == [("a", 2), ("b", 1)]
