def zero_sum_exists(a):
    seen = {0}
    total = 0
    for x in a:
        total += x
        if total in seen:
            return True
        seen.add(total)
    return False


if __name__ == "__main__":
    assert zero_sum_exists([4, 3, -3]) == True
