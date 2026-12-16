import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "heap"))
from heapSort import heapSort
from linearSorts import bucketSort, countingSort, radixSort
from shellSorts import halvingGaps, knuthGaps, shellSort
from sortChecks import Record

SHELL_SAMPLE = [52, 17, 83, 4, 66, 29, 91, 38, 12, 75, 46, 8, 60, 23, 99]
COUNT_SAMPLE = [4, 1, 3, 4, 2, 1, 3, 4, 0]
RADIX_SAMPLE = [512, 87, 304, 965, 230, 48, 771, 603]
BUCKET_SAMPLE = [0.42, 0.07, 0.91, 0.33, 0.58, 0.15, 0.36, 0.84, 0.61, 0.29]


def shellHalving(a):
    shellSort(a, halvingGaps(len(a)))


def countingByKey(a):
    return countingSort(a, key=lambda r: r.key)


def run(sort, a):
    b = a[:]
    out = sort(b)
    return b if out is None else out


def stableOn(sort, keys):
    records = [Record(x, i) for i, x in enumerate(keys)]
    out = run(sort, records)
    return [r.tag for r in out] == [r.tag for r in sorted(records, key=lambda r: r.key)]


def comparisons(sort, keys):
    records = [Record(x, i) for i, x in enumerate(keys)]
    Record.comparisons = 0
    run(sort, records)
    return Record.comparisons


def shellMoves(a, gaps):
    a = a[:]
    moves = []
    for gap in gaps:
        count = 0
        for start in range(gap):
            for i in range(start + gap, len(a), gap):
                item = a[i]
                j = i - gap
                while j >= 0 and item < a[j]:
                    a[j + gap] = a[j]
                    j -= gap
                    count += 1
                a[j + gap] = item
        moves.append(count)
    return moves


def randomChecks(trials=300, seed=2027):
    rng = random.Random(seed)
    unstable = {"heapSort": 0, "shellSort": 0, "countingSort": 0}
    for _ in range(trials):
        n = rng.randint(0, 40)
        keys = [rng.randint(0, rng.choice([3, 10, 1000])) for _ in range(n)]
        for sort in [heapSort, shellSort, shellHalving, radixSort]:
            assert run(sort, keys) == sorted(keys), (sort.__name__, keys)
        signed = [rng.randint(-50, 50) for _ in range(n)]
        assert countingSort(signed) == sorted(signed), signed
        reals = [rng.random() for _ in range(n)]
        assert bucketSort(reals) == sorted(reals), reals
        for name, sort in [("heapSort", heapSort), ("shellSort", shellSort), ("countingSort", countingByKey)]:
            unstable[name] += not stableOn(sort, keys)
    return unstable


if __name__ == "__main__":
    print("heapSort:    ", heapSort([35, 12, 48, 7, 26, 3, 41, 19]))
    a = SHELL_SAMPLE[:]
    shellSort(a, [7, 3, 1])
    print("shellSort:   ", a)
    print("countingSort:", countingSort(COUNT_SAMPLE))
    print("radixSort:   ", radixSort(RADIX_SAMPLE))
    print("bucketSort:  ", bucketSort(BUCKET_SAMPLE))
    n = 1000
    distinct = random.Random(1).sample(range(n), n)
    print("heapSort comparisons, n = 1000: distinct", comparisons(heapSort, distinct), "equal", comparisons(heapSort, [5] * n))
    rng = random.Random(2)
    big = [rng.randrange(10 ** 6) for _ in range(10 ** 4)]
    print("shell moves, n = 10000, knuth gaps:", dict(zip(knuthGaps(len(big)), shellMoves(big, knuthGaps(len(big))))))
    print("insertion moves, n = 10000:", shellMoves(big, [1])[0])
    print("unstable cases:", randomChecks())
    print("300 random lists: heap, shell, counting, radix, bucket agree with sorted()")
