def max_nonadjacent_sum(a):
    prev = best = 0
    for x in a:
        prev, best = best, max(best, prev + x)
    return best


if __name__ == "__main__":
    assert max_nonadjacent_sum([2, 7, 9, 3, 1]) == 12
