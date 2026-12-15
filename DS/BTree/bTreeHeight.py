import math
import random

from bTree import BTree, height


def upperBound(n, maxKeys):
    return 1 + math.floor(math.log((n + 1) / 2, maxKeys // 2 + 1))


def lowerBound(n, maxKeys):
    return math.ceil(math.log(n + 1, maxKeys + 1))


if __name__ == "__main__":
    n = 100000
    keys = list(range(n))
    random.Random(2027).shuffle(keys)
    print(f"n = {n}")
    print("K, lower bound, random order, sorted order, upper bound")
    for maxKeys in (2, 5, 50, 500):
        randomTree = BTree(maxKeys, keys)
        sortedTree = BTree(maxKeys, range(n))
        print(maxKeys, lowerBound(n, maxKeys), height(randomTree.root), height(sortedTree.root), upperBound(n, maxKeys))
