class MaxHeap:
    def __init__(self, items=()):
        self.a = list(items)
        self.buildHeap()

    def __len__(self):
        return len(self.a)

    def isEmpty(self):
        return len(self.a) == 0

    def max(self):
        if self.isEmpty():
            raise IndexError("max from empty heap")
        return self.a[0]

    def swap(self, i, j):
        self.a[i], self.a[j] = self.a[j], self.a[i]

    def insert(self, x):
        self.a.append(x)
        self.percolateUp(len(self.a) - 1)

    def percolateUp(self, i):
        parent = (i - 1) // 2
        if i > 0 and self.a[i] > self.a[parent]:
            self.swap(i, parent)
            self.percolateUp(parent)

    def deleteMax(self):
        if self.isEmpty():
            raise IndexError("deleteMax from empty heap")
        top = self.a[0]
        last = self.a.pop()
        if not self.isEmpty():
            self.a[0] = last
            self.percolateDown(0)
        return top

    def percolateDown(self, k):
        child = 2 * k + 1
        right = 2 * k + 2
        if child < len(self.a):
            if right < len(self.a) and self.a[right] > self.a[child]:
                child = right
            if self.a[child] > self.a[k]:
                self.swap(k, child)
                self.percolateDown(child)

    def buildHeap(self):
        for i in range(len(self.a) // 2 - 1, -1, -1):
            self.percolateDown(i)


if __name__ == "__main__":
    h = MaxHeap([9, 7, 8, 4, 3, 3, 5, 2, 1])
    h.insert(8)
    print("insert(8):  ", h.a)
    print("deleteMax():", h.deleteMax(), h.a)
    b = MaxHeap([4, 1, 8, 7, 3, 3, 5, 2, 9])
    print("buildHeap:  ", b.a)
    print("deleteMax until empty:", [b.deleteMax() for _ in range(len(b))])
