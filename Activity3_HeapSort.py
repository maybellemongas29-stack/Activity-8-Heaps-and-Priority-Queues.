
def heap_sort(arr):
    heap = arr[:]
    n = len(heap)

    def sift_down(index, size):
        while True:
            largest = index
            left = 2 * index + 1
            right = 2 * index + 2

            if left < size and heap[left] > heap[largest]:
                largest = left

            if right < size and heap[right] > heap[largest]:
                largest = right

            if largest == index:
                break

            heap[index], heap[largest] = heap[largest], heap[index]
            index = largest

    for i in range(n // 2 - 1, -1, -1):
        sift_down(i, n)

    for i in range(n - 1, 0, -1):
        heap[0], heap[i] = heap[i], heap[0]
        sift_down(0, i)

    return heap


if __name__ == "__main__":
    tests = [
        [4, 10, 3, 5, 1],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [4, 2, 4, 1, 2],
        [],
        [7],
        [9, 3, 9, 1, 5, 3]
    ]

    for values in tests:
        print("Original:", values)
        print("Sorted:", heap_sort(values))
