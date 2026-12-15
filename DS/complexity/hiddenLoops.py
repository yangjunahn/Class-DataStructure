import random

from timing import elapsed


def buildByAppend(n):
    A = []
    for i in range(n):
        A.append(i)
    return A


def buildByInsertFront(n):
    A = []
    for i in range(n):
        A.insert(0, i)
    return A


def countCommonList(A, B):
    count = 0
    for x in A:
        if x in B:
            count += 1
    return count


def countCommonSet(A, B):
    lookup = set(B)
    count = 0
    for x in A:
        if x in lookup:
            count += 1
    return count


def uniqueItems(A):
    result = []
    for x in A:
        if x not in result:
            result.append(x)
    return result


if __name__ == "__main__":
    for n in (10 ** 4, 2 * 10 ** 4, 4 * 10 ** 4):
        print(f"n = {n:>6}  append {elapsed(buildByAppend, n):.4f} s  insert(0) {elapsed(buildByInsertFront, n):.4f} s")
    for n in (10 ** 3, 2 * 10 ** 3, 4 * 10 ** 3):
        A = random.sample(range(10 * n), n)
        B = random.sample(range(10 * n), n)
        print(f"n = {n:>6}  list {elapsed(countCommonList, A, B):.4f} s  set {elapsed(countCommonSet, A, B):.6f} s")
