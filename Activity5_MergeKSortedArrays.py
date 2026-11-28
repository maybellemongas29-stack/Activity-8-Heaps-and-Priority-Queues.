
import heapq


def merge_k_sorted_arrays(arrays):
    heap = []

    for i, array in enumerate(arrays):
        if array:
            heapq.heappush(heap, (array[0], i, 0))

    result = []

    while heap:
        value, array_index, element_index = heapq.heappop(heap)
        result.append(value)

        next_index = element_index + 1

        if next_index < len(arrays[array_index]):
            next_value = arrays[array_index][next_index]
            heapq.heappush(heap, (next_value, array_index, next_index))

    return result


if __name__ == "__main__":
    tests = [
        [[1, 4, 7], [2, 5, 8], [3, 6, 9]],
        [[1, 3], [], [2, 4, 6]],
        [[5], [1], [3]],
        [[1, 1, 3], [1, 2, 2], [2, 3, 3]],
        []
    ]

    for arrays in tests:
        result = merge_k_sorted_arrays(arrays)
        print("Arrays:", arrays)
        print("Merged:", result)
        print("Verified:", result == sorted(
            value for array in arrays for value in array
        ))
