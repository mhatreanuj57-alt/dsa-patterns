def majority(a):
    votes = 0
    for x in a:
        if not votes:
            candidate = x
        votes += 1 if x == candidate else -1
    if a and a.count(candidate) > len(a) // 2:
        return candidate
    return None


if __name__ == "__main__":
    assert majority([2, 3, 2]) == 2
