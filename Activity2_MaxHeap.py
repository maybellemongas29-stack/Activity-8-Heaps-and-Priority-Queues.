
class MaxHeap:
    def __init__(self):
        self.heap = []

    def size(self):
        return len(self.heap)

    def peek(self):
        return self.heap[0] if self.heap else None

    def insert(self, value):
        self.heap.append(value)
        self._sift_up(len(self.heap) - 1)

    def extract(self):
        if not self.heap:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        root = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sift_down(0)
        return root

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self.heap[index] <= self.heap[parent]:
                break
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent

    def _sift_down(self, index):
        size = len(self.heap)

        while True:
            largest = index
            left = 2 * index + 1
            right = 2 * index + 2

            if left < size and self.heap[left] > self.heap[largest]:
                largest = left

            if right < size and self.heap[right] > self.heap[largest]:
                largest = right

            if largest == index:
                break

            self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
            index = largest


if __name__ == "__main__":
    heap = MaxHeap()

    for value in [5, 9, 11, 14, 19, 17, 18, 13]:
        heap.insert(value)

    print("Peek:", heap.peek())
    print("Size:", heap.size())
    print("Extract:", [heap.extract() for _ in range(heap.size())])
    print("Empty extract:", heap.extract())

    for values in [[], [7], [4, 4, 2, 2], [12, 5, 19, 3, 8, 1]]:
        test = MaxHeap()
        for value in values:
            test.insert(value)
        print("Test:", [test.extract() for _ in range(test.size())])
