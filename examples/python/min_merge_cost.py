from heapq import heapify, heappop, heappush


def min_merge_cost(a):
    heap = list(a)
    heapify(heap)
    cost = 0
    while len(heap) > 1:
        weight = heappop(heap) + heappop(heap)
        cost += weight
        heappush(heap, weight)
    return cost


if __name__ == "__main__":
    assert min_merge_cost([2, 3, 4]) == 14
