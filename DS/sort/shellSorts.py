def gapInsertionSort(a, start, gap):
    for i in range(start + gap, len(a), gap):
        item = a[i]
        j = i - gap
        while j >= 0 and item < a[j]:
            a[j + gap] = a[j]
            j -= gap
        a[j + gap] = item


def knuthGaps(n):
    gaps = [1]
    while 3 * gaps[-1] + 1 <= n // 3:
        gaps.append(3 * gaps[-1] + 1)
    return gaps[::-1]


def halvingGaps(n):
    gaps = []
    gap = n // 2
    while gap > 0:
        gaps.append(gap)
        gap //= 2
    return gaps


def shellSort(a, gaps=None):
    if gaps is None:
        gaps = knuthGaps(len(a))
    for gap in gaps:
        for start in range(gap):
            gapInsertionSort(a, start, gap)


if __name__ == "__main__":
    a = [52, 17, 83, 4, 66, 29, 91, 38, 12, 75, 46, 8, 60, 23, 99]
    for gap in [7, 3, 1]:
        for start in range(gap):
            gapInsertionSort(a, start, gap)
        print(f"gap {gap}: {a}")
    print("knuthGaps(1000):", knuthGaps(1000))
    print("halvingGaps(1000):", halvingGaps(1000))
