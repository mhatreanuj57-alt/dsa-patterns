def rainwater(a):
    left, right = 0, len(a)-1
    low = water = 0
    while left <= right:
        if a[left] <= a[right]:
            h = a[left]
            left += 1
        else:
            h = a[right]
            right -= 1
        low = max(low, h)
        water += low - h
    return water


if __name__ == "__main__":
    assert rainwater([3, 0, 2, 0, 4]) == 7
