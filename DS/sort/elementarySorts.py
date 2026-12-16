def theLargest(a, last):
    largest = 0
    for i in range(1, last + 1):
        if a[largest] < a[i]:
            largest = i
    return largest


def selectionSort(a):
    for last in range(len(a) - 1, 0, -1):
        k = theLargest(a, last)
        a[k], a[last] = a[last], a[k]


def bubbleSort(a):
    for last in range(len(a) - 1, 0, -1):
        swapped = False
        for i in range(last):
            if a[i + 1] < a[i]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
        if not swapped:
            return


def insertionSort(a):
    for i in range(1, len(a)):
        item = a[i]
        j = i - 1
        while j >= 0 and item < a[j]:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = item


if __name__ == "__main__":
    for sort in [selectionSort, bubbleSort, insertionSort]:
        a = [35, 12, 48, 7, 26, 3, 41, 19]
        sort(a)
        print(f"{sort.__name__:13s} {a}")
