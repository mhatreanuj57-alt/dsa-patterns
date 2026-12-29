def stable_unique(a):
    return list(dict.fromkeys(a))


if __name__ == "__main__":
    assert stable_unique([2, 1, 2]) == [2, 1]
