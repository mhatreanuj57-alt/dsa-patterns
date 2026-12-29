def cancel_adjacent(a):
    stack = []
    for c in a:
        if stack and c == stack[-1]:
            stack.pop()
        else:
            stack.append(c)
    return "".join(stack)


if __name__ == "__main__":
    assert cancel_adjacent("abbaca") == "ca"
