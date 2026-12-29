def pivot_index(a):
    left, right = 0, sum(a)
    for i, x in enumerate(a):
        right -= x
        if left == right:
            return i
        left += x
    return -1


if __name__ == "__main__":
    assert pivot_index([1, 7, 3, 6, 5, 6]) == 3
