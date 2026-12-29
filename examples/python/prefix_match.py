def prefix_match(a):
    if not a:
        return ""
    lo, hi = min(a), max(a)
    for i, (x, y) in enumerate(zip(lo, hi)):
        if x != y:
            return lo[:i]
    return lo


if __name__ == "__main__":
    assert prefix_match(["flight", "fly"]) == "fl"
