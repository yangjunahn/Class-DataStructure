from maxHeap import MaxHeap


class CountingHeap(MaxHeap):
    def __init__(self, items=()):
        self.swaps = 0
        super().__init__(items)

    def swap(self, i, j):
        self.swaps += 1
        super().swap(i, j)


def buildSwaps(n):
    return CountingHeap(range(n)).swaps


def insertSwaps(n):
    h = CountingHeap()
    for x in range(n):
        h.insert(x)
    return h.swaps


if __name__ == "__main__":
    print(f"{'n':>9} {'buildHeap':>11} {'per item':>9} {'n inserts':>11} {'per item':>9}")
    for p in range(10, 21, 2):
        n = 2 ** p
        b, s = buildSwaps(n), insertSwaps(n)
        print(f"{n:>9} {b:>11} {b / n:>9.2f} {s:>11} {s / n:>9.2f}")
