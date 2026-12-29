def anagram_groups(a):
    groups = {}
    for word in a:
        groups.setdefault(tuple(sorted(word)), []).append(word)
    return list(groups.values())


if __name__ == "__main__":
    assert anagram_groups(["tea", "rat", "eat"]) == [["tea", "eat"], ["rat"]]
