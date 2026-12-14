def binarySearch(A, x):
    low, high = 0, len(A) - 1
    while low <= high:
        mid = (low + high) // 2
        if A[mid] < x:
            low = mid + 1
        elif A[mid] > x:
            high = mid - 1
        else:
            return mid
    return None


def binarySearchRec(A, x, low, high):
    if low > high:
        return None
    mid = (low + high) // 2
    if A[mid] < x:
        return binarySearchRec(A, x, mid + 1, high)
    if A[mid] > x:
        return binarySearchRec(A, x, low, mid - 1)
    return mid


if __name__ == "__main__":
    A = [1, 2, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 19, 22, 25, 29, 31]
    print(binarySearch(A, 11), binarySearchRec(A, 11, 0, len(A) - 1))
    print(binarySearch(A, 9), binarySearchRec(A, 9, 0, len(A) - 1))
