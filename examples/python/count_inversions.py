def count_inversions(a):
    return sum(x > y for i, x in enumerate(a) for y in a[i+1:])


if __name__ == "__main__":
    assert count_inversions([3, 1, 2]) == 2
