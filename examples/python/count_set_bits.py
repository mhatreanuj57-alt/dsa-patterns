def count_set_bits(a):
    if a < 0:
        raise ValueError("Expected nonnegative input")
    count = 0
    while a:
        a &= a - 1
        count += 1
    return count


if __name__ == "__main__":
    assert count_set_bits(13) == 3
