def palindrome_clean(a):
    s = [c for c in a.casefold() if c.isalnum()]
    return s == s[::-1]


if __name__ == "__main__":
    assert palindrome_clean("Never odd or even!") == True
