def merge_intervals(a):
    out = []
    for lo, hi in sorted(a):
        if out and lo <= out[-1][1]:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    return out


if __name__ == "__main__":
    assert merge_intervals([[3, 6], [1, 4]]) == [[1, 6]]
