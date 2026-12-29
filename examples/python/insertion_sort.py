def insertion_sort(a):
    out = list(a)
    for i in range(1, len(out)):
        j = i
        while j and out[j] < out[j-1]:
            out[j], out[j-1] = out[j-1], out[j]
            j -= 1
    return out


if __name__ == "__main__":
    assert insertion_sort([3, 1, 2]) == [1, 2, 3]
