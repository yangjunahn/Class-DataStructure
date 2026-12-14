def maxIndex(A, last):
    k = 0
    for i in range(1, last + 1):
        if A[i] > A[k]:
            k = i
    return k


def selectionSort(A):
    for last in range(len(A) - 1, 0, -1):
        k = maxIndex(A, last)
        A[k], A[last] = A[last], A[k]
    return A


def selectionSortRec(A, last=None):
    if last is None:
        last = len(A) - 1
    if last > 0:
        k = maxIndex(A, last)
        A[k], A[last] = A[last], A[k]
        selectionSortRec(A, last - 1)
    return A


if __name__ == "__main__":
    print(selectionSort([29, 10, 14, 37, 13]))
    print(selectionSortRec([29, 10, 14, 37, 13]))
