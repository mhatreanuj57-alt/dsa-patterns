def pascal_row(a):
    row = [1]
    for i in range(a):
        row.append(row[-1] * (a-i) // (i+1))
    return row


if __name__ == "__main__":
    assert pascal_row(4) == [1, 4, 6, 4, 1]
