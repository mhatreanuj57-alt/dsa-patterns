def selection_sort(a):
    out = list(a)
    for i in range(len(out)):
        j = min(range(i, len(out)), key=out.__getitem__)
        out[i], out[j] = out[j], out[i]
    return out


if __name__ == "__main__":
    assert selection_sort([2, 2, 1]) == [1, 2, 2]
