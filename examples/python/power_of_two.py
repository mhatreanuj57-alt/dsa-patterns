def power_of_two(a):
    return a > 0 and (a & (a-1)) == 0


if __name__ == "__main__":
    assert power_of_two(32) == True
