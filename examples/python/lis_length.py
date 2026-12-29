from bisect import bisect_left


def lis_length(a):
    tails = []
    for x in a:
        i = bisect_left(tails, x)
        tails[i:i+1] = [x]
    return len(tails)


if __name__ == "__main__":
    assert lis_length([4, 1, 2, 2, 3]) == 3
