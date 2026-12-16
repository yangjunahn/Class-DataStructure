import random


def merge(a, p, q, r):
    i, j = p, q + 1
    tmp = []
    while i <= q and j <= r:
        if a[j] < a[i]:
            tmp.append(a[j])
            j += 1
        else:
            tmp.append(a[i])
            i += 1
    tmp += a[i:q + 1] + a[j:r + 1]
    a[p:r + 1] = tmp


def mergeSort(a, p=0, r=None):
    if r is None:
        r = len(a) - 1
    if p < r:
        q = (p + r) // 2
        mergeSort(a, p, q)
        mergeSort(a, q + 1, r)
        merge(a, p, q, r)


def partition(a, p, r):
    pivot = a[r]
    i = p - 1
    for j in range(p, r):
        if a[j] < pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[r] = a[r], a[i + 1]
    return i + 1


def quickSort(a, p=0, r=None):
    if r is None:
        r = len(a) - 1
    if p < r:
        q = partition(a, p, r)
        quickSort(a, p, q - 1)
        quickSort(a, q + 1, r)


def quickSortRandom(a, p=0, r=None):
    if r is None:
        r = len(a) - 1
    if p < r:
        k = random.randint(p, r)
        a[k], a[r] = a[r], a[k]
        q = partition(a, p, r)
        quickSortRandom(a, p, q - 1)
        quickSortRandom(a, q + 1, r)


def partition3(a, p, r):
    pivot = a[random.randint(p, r)]
    lt, i, gt = p, p, r
    while i <= gt:
        if a[i] < pivot:
            a[lt], a[i] = a[i], a[lt]
            lt += 1
            i += 1
        elif pivot < a[i]:
            a[i], a[gt] = a[gt], a[i]
            gt -= 1
        else:
            i += 1
    return lt, gt


def quickSort3(a, p=0, r=None):
    if r is None:
        r = len(a) - 1
    if p < r:
        lt, gt = partition3(a, p, r)
        quickSort3(a, p, lt - 1)
        quickSort3(a, gt + 1, r)


if __name__ == "__main__":
    for sort in [mergeSort, quickSort, quickSortRandom, quickSort3]:
        a = [35, 12, 48, 7, 26, 3, 41, 19]
        sort(a)
        print(f"{sort.__name__:15s} {a}")
