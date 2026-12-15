import math

GOLDEN = (math.sqrt(5) - 1) / 2


def divisionHash(x, m):
    return x % m


def multiplicationHash(x, m, a=GOLDEN):
    return math.floor((x * a % 1) * m)


def stringHash(s, m, base=31):
    h = 0
    for ch in s:
        h = (h * base + ord(ch)) % m
    return h


def bucketCounts(keys, hashOf, m):
    counts = [0] * m
    for x in keys:
        counts[hashOf(x, m)] += 1
    return counts

