def single_unpaired(a):
    result = 0
    for x in a:
        result ^= x
    return result


if __name__ == "__main__":
    assert single_unpaired([2, 3, 2]) == 3
