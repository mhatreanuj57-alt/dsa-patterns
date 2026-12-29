def quick_sort(a):
    if len(a) < 2:
        return a
    p = a[len(a)//2]
    return quick_sort([x for x in a if x < p]) + [x for x in a if x == p] + quick_sort([x for x in a if x > p])


if __name__ == "__main__":
    assert quick_sort([3, -1, 3]) == [-1, 3, 3]
