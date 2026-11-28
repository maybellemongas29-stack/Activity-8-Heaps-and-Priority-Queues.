
import heapq


def kth_largest(numbers, k):
    if k < 1 or k > len(numbers):
        raise ValueError("Invalid value of k")

    heap = []

    for number in numbers:
        heapq.heappush(heap, number)

        if len(heap) > k:
            heapq.heappop(heap)

    return heap[0]


if __name__ == "__main__":
    tests = [
        ([3, 2, 1, 5, 6, 4], 2),
        ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4),
        ([7], 1),
        ([4, 4, 2, 2], 2),
        ([12, 5, 19, 3, 8, 1], 3)
    ]

    for numbers, k in tests:
        result = kth_largest(numbers, k)
        expected = sorted(numbers, reverse=True)[k - 1]
        print("Numbers:", numbers)
        print("K:", k)
        print("Kth Largest:", result)
        print("Verified:", result == expected)
