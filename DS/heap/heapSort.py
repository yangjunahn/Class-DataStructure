def percolateDown(a, k, end):
    child = 2 * k + 1
    right = 2 * k + 2
    if child < end:
        if right < end and a[right] > a[child]:
            child = right
        if a[child] > a[k]:
            a[k], a[child] = a[child], a[k]
            percolateDown(a, child, end)


def heapSort(a):
    for i in range(len(a) // 2 - 1, -1, -1):
        percolateDown(a, i, len(a))
    for end in range(len(a) - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        percolateDown(a, 0, end)
    return a


if __name__ == "__main__":
    a = [4, 1, 8, 7, 3, 3, 5, 2, 9]
    for i in range(len(a) // 2 - 1, -1, -1):
        percolateDown(a, i, len(a))
    print("heap:  ", a)
    for end in range(len(a) - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        percolateDown(a, 0, end)
        print(f"end={end}:", a[:end], a[end:])
    print("sorted:", heapSort([10, 40, 30, 5, 12, 6, 15, 9, 60, 5]))
