from elementarySorts import insertionSort


def countingSort(a, key=lambda x: x):
    if not a:
        return []
    keys = [key(x) for x in a]
    low = min(keys)
    count = [0] * (max(keys) - low + 1)
    for k in keys:
        count[k - low] += 1
    for v in range(1, len(count)):
        count[v] += count[v - 1]
    b = [None] * len(a)
    for i in range(len(a) - 1, -1, -1):
        count[keys[i] - low] -= 1
        b[count[keys[i] - low]] = a[i]
    return b


def radixSort(a, base=10):
    if not a:
        return []
    largest = max(a)
    place = 1
    while largest // place > 0:
        a = countingSort(a, key=lambda x: x // place % base)
        place *= base
    return a


def bucketSort(a):
    n = len(a)
    buckets = [[] for _ in range(n)]
    for x in a:
        buckets[int(n * x)].append(x)
    for bucket in buckets:
        insertionSort(bucket)
    return [x for bucket in buckets for x in bucket]


if __name__ == "__main__":
    print("countingSort:", countingSort([4, 1, 3, 4, 2, 1, 3, 4, 0]))
    print("countingSort:", countingSort([3, -2, 0, 5, -2, 1]))
    print("radixSort:   ", radixSort([512, 87, 304, 965, 230, 48, 771, 603]))
    print("bucketSort:  ", bucketSort([0.42, 0.07, 0.91, 0.33, 0.58, 0.15, 0.36, 0.84, 0.61, 0.29]))
