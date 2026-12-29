def palindrome_count(a):
    total = 0
    for center in range(2*len(a)-1):
        i, j = center//2, (center+1)//2
        while i >= 0 and j < len(a) and a[i] == a[j]:
            total += 1
            i -= 1
            j += 1
    return total


if __name__ == "__main__":
    assert palindrome_count("aaa") == 6
