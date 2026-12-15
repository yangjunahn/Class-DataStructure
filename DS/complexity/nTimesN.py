def multiplyOnce(n):
    total = n * n
    return total


def addRepeated(n):
    total = 0
    for i in range(n):
        total += n
    return total


def addOnes(n):
    total = 0
    for i in range(n):
        for j in range(n):
            total += 1
    return total


if __name__ == "__main__":
    for n in (1, 10, 100):
        print(n, multiplyOnce(n), addRepeated(n), addOnes(n))
