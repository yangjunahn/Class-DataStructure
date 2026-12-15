def sample1(A):
    k = len(A) // 2
    return A[k]


def sample2(A):
    total = 0
    for x in A:
        total += x
    return total


def sample3(A):
    total = 0
    for x in A:
        for y in A:
            total += x * y
    return total


def sample5(A):
    n = len(A)
    total = 0
    for i in range(n - 1):
        for j in range(i + 1, n):
            total += A[i] * A[j]
    return total


if __name__ == "__main__":
    A = [3, 1, 4, 1, 5]
    print(sample1(A), sample2(A), sample3(A), sample5(A))
