import random

from divideSorts import mergeSort, quickSort, quickSort3, quickSortRandom
from elementarySorts import bubbleSort, insertionSort, selectionSort

SAMPLE = [35, 12, 48, 7, 26, 3, 41, 19]
SORTS = [selectionSort, bubbleSort, insertionSort, mergeSort, quickSort, quickSortRandom, quickSort3]


class Record:
    comparisons = 0

    def __init__(self, key, tag):
        self.key = key
        self.tag = tag

    def __lt__(self, other):
        Record.comparisons += 1
        return self.key < other.key

    def __repr__(self):
        return f"{self.key}{self.tag}"


def comparisons(sort, keys):
    a = [Record(x, i) for i, x in enumerate(keys)]
    Record.comparisons = 0
    sort(a)
    return Record.comparisons


def isStable(sort, keys):
    a = [Record(x, i) for i, x in enumerate(keys)]
    sort(a)
    return [r.tag for r in a] == [r.tag for r in sorted((Record(x, i) for i, x in enumerate(keys)), key=lambda r: r.key)]


def randomChecks(trials=300, seed=2027):
    rng = random.Random(seed)
    random.seed(seed)
    unstable = {sort.__name__: 0 for sort in SORTS}
    for _ in range(trials):
        n = rng.randint(0, 30)
        keys = [rng.randint(0, rng.choice([3, 10, 1000])) for _ in range(n)]
        for sort in SORTS:
            a = keys[:]
            sort(a)
            assert a == sorted(keys), (sort.__name__, keys)
            unstable[sort.__name__] += not isStable(sort, keys)
    return unstable


def partitionWithoutMoving(a, p, r, limit=1000):
    pivot = a[p]
    low, high = p, r
    for _ in range(limit):
        if low >= high:
            return high
        while a[low] < pivot:
            low += 1
        while pivot < a[high]:
            high -= 1
        if low < high:
            a[low], a[high] = a[high], a[low]
    return None


def quickSortWithoutMoving(a, p=0, r=None):
    if r is None:
        r = len(a) - 1
    if p < r:
        q = partitionWithoutMoving(a, p, r, limit=10 ** 12)
        quickSortWithoutMoving(a, p, q - 1)
        quickSortWithoutMoving(a, q + 1, r)


def recursionDepthError(n):
    try:
        quickSort(list(range(n)))
        return None
    except RecursionError as e:
        return type(e).__name__


if __name__ == "__main__":
    for sort in SORTS:
        a = SAMPLE[:]
        sort(a)
        print(f"{sort.__name__:15s} {a}")
    print("unstable cases:", randomChecks())
    print("stable on [2, 2, 1]:", {s.__name__: isStable(s, [2, 2, 1]) for s in SORTS[:4]})
    n = 1000
    for label, keys in [("random", random.Random(1).sample(range(n), n)), ("sorted", list(range(n))),
                        ("reversed", list(range(n, 0, -1)))]:
        print(label, {s.__name__: comparisons(s, keys) for s in SORTS[:4]})
    print("[5, 5, 5]:", partitionWithoutMoving([5, 5, 5], 0, 2))
    print("[2, 7, 2, 1, 2]:", partitionWithoutMoving([2, 7, 2, 1, 2], 0, 4))
    print("[5, 3, 8, 1, 9]:", partitionWithoutMoving([5, 3, 8, 1, 9], 0, 4))
    print("quickSort(list(range(2000))):", recursionDepthError(2000))
    print("300 random lists: all sorts agree with sorted()")
