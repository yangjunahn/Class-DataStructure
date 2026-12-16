import random
import sys
import time

from divideSorts import mergeSort, quickSort, quickSort3, quickSortRandom
from elementarySorts import bubbleSort, insertionSort, selectionSort

ELEMENTARY = [selectionSort, bubbleSort, insertionSort]
ADVANCED = [mergeSort, quickSort, quickSortRandom, quickSort3, sorted]
N = 5000


def best(sort, keys, repeat=3):
    times = []
    for _ in range(repeat):
        a = keys[:]
        t = time.perf_counter()
        sort(a)
        times.append(time.perf_counter() - t)
    return min(times)


def inputs(n, rng):
    return {"random": [rng.randrange(n) for _ in range(n)], "sorted": list(range(n)),
            "reversed": list(range(n, 0, -1)), "equal": [7] * n,
            "fewDistinct": [rng.randrange(3) for _ in range(n)]}


def measure(seed=2027):
    sys.setrecursionlimit(4 * N)
    rng = random.Random(seed)
    random.seed(seed)
    rows = []
    for n in [1000, 2000, 4000]:
        for kind, keys in inputs(n, rng).items():
            if kind in ("random", "sorted", "reversed"):
                for sort in ELEMENTARY:
                    rows.append({"n": n, "input": kind, "sort": sort.__name__, "seconds": best(sort, keys)})
    for kind, keys in inputs(N, rng).items():
        for sort in ADVANCED:
            rows.append({"n": N, "input": kind, "sort": sort.__name__, "seconds": best(sort, keys)})
    keys = [rng.randrange(10 ** 6) for _ in range(10 ** 5)]
    for sort in ADVANCED:
        rows.append({"n": 10 ** 5, "input": "random", "sort": sort.__name__, "seconds": best(sort, keys)})
    return rows


if __name__ == "__main__":
    print("best of 3, milliseconds")
    for r in measure():
        print(f"n={r['n']:6d} {r['input']:11s} {r['sort']:15s} {r['seconds'] * 1000:9.1f}")
