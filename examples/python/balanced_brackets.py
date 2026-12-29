def balanced_brackets(a):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for c in a:
        if c in pairs.values():
            stack.append(c)
        elif c in pairs and (not stack or stack.pop() != pairs[c]):
            return False
    return not stack


if __name__ == "__main__":
    assert balanced_brackets("([])") == True
