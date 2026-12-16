import random
import sys

from divideSorts import mergeSort, quickSortRandom
from elementarySorts import insertionSort
from linearSorts import bucketSort, countingSort, radixSort
from moreSortChecks import heapSort, shellHalving
from shellSorts import shellSort
from sortTimes import best

COMPARISON = [heapSort, shellSort, shellHalving, mergeSort, quickSortRandom, sorted]
LINEAR = [countingSort, radixSort]


def measure(seed=2027):
    sys.setrecursionlimit(10000)
    rng = random.Random(seed)
    random.seed(seed)
    rows = []
    for n in [10 ** 4, 10 ** 5]:
        keys = [rng.randrange(n) for _ in range(n)]
        sorts = ([insertionSort] if n == 10 ** 4 else []) + COMPARISON + LINEAR
        for sort in sorts:
            rows.append({"n": n, "input": "random", "sort": sort.__name__, "seconds": best(sort, keys, 1 if sort is insertionSort else 3)})
    n = 10 ** 4
    wide = [rng.randrange(10 ** 7) for _ in range(n)]
    for sort in LINEAR + [sorted]:
        rows.append({"n": n, "input": "wideRange", "sort": sort.__name__, "seconds": best(sort, wide)})
    for label, keys in [("uniform", [rng.random() for _ in range(n)]), ("clustered", [rng.random() / n for _ in range(n)])]:
        for sort in [bucketSort, sorted]:
            rows.append({"n": n, "input": label, "sort": sort.__name__, "seconds": best(sort, keys, 1)})
    for label, keys in [("random", [rng.randrange(n) for _ in range(n)]), ("equal", [7] * n)]:
        rows.append({"n": n, "input": label + "Heap", "sort": "heapSort", "seconds": best(heapSort, keys)})
    return rows


if __name__ == "__main__":
    print("best of 3 (insertion and bucket: 1 run), milliseconds")
    for r in measure():
        print(f"n={r['n']:6d} {r['input']:10s} {r['sort']:15s} {r['seconds'] * 1000:9.1f}")
