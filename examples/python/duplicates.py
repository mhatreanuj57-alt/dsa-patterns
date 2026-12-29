def duplicates(a):
    seen = set()
    result = set()
    for x in a:
        if x in seen:
            result.add(x)
        seen.add(x)
    return result


if __name__ == "__main__":
    assert duplicates([3, 1, 3, 2, 1]) == {1, 3}
