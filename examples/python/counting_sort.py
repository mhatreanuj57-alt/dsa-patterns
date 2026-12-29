from collections import Counter


def counting_sort(a):
    counts = Counter(a)
    if not counts:
        return []
    return [x for x in range(min(a), max(a)+1) for _ in range(counts[x])]


if __name__ == "__main__":
    assert counting_sort([4, 2, 2]) == [2, 2, 4]
