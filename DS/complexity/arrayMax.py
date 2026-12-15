def arrayMax(A):
    largest = A[0]
    for i in range(1, len(A)):
        if largest < A[i]:
            largest = A[i]
    return largest


if __name__ == "__main__":
    print(arrayMax([31, 8, 48, 73, 11, 3, 20, 29, 65, 15]))
