from heapq import heapify, heappop


def heap_sort(a):
    heap = list(a)
    heapify(heap)
    return [heappop(heap) for _ in range(len(heap))]


if __name__ == "__main__":
    assert heap_sort([5, 2, 8]) == [2, 5, 8]
