import heapq
import random

from heap import Heap
from maxHeap import MaxHeap


class ReferenceHeap:
    def __init__(self, items=()):
        self.a = [-x for x in items]
        self.buildHeap()

    def buildHeap(self):
        heapq.heapify(self.a)

    def insert(self, x):
        heapq.heappush(self.a, -x)

    def deleteMax(self):
        return -heapq.heappop(self.a)

    def max(self):
        return -self.a[0]

    def isEmpty(self):
        return len(self.a) == 0


def outcome(action):
    try:
        return action()
    except Exception as e:
        return type(e).__name__


def insertThenDelete(heapClass, values, deletions):
    h = heapClass()
    for x in values:
        h.insert(x)
    taken = [h.deleteMax() for _ in range(deletions)]
    return taken, h.isEmpty()


def buildThenDelete(heapClass, values):
    h = heapClass(list(values))
    h.buildHeap()
    taken = []
    while not h.isEmpty():
        taken.append(h.deleteMax())
    return taken


def refillAfterEmpty(heapClass):
    h = heapClass()
    h.insert(4)
    h.deleteMax()
    h.insert(2)
    h.insert(6)
    return h.max(), h.deleteMax(), h.deleteMax(), h.isEmpty()


def randomOperations(heapClass, seed):
    rng = random.Random(seed)
    h = heapClass()
    size = 0
    log = []
    for _ in range(300):
        if size > 0 and rng.random() < 0.4:
            log.append(h.deleteMax())
            size -= 1
        else:
            h.insert(rng.randint(0, 20))
            size += 1
    return log


CASES = [
    ("deleteMax from empty", lambda c: insertThenDelete(c, [], 1)),
    ("max of empty", lambda c: c().max()),
    ("the only item", lambda c: insertThenDelete(c, [7], 1)),
    ("delete until empty", lambda c: insertThenDelete(c, [3, 1, 2], 3)),
    ("duplicates", lambda c: insertThenDelete(c, [5, 5, 3, 5, 1], 5)),
    ("negative numbers", lambda c: insertThenDelete(c, [-3, -1, -7, 0], 4)),
    ("sorted input", lambda c: insertThenDelete(c, list(range(10)), 10)),
    ("buildHeap of empty", lambda c: buildThenDelete(c, [])),
    ("buildHeap of one item", lambda c: buildThenDelete(c, [7])),
    ("buildHeap with duplicates", lambda c: buildThenDelete(c, [4, 1, 8, 7, 3, 3, 5, 2, 9])),
    ("insert after emptying", refillAfterEmpty),
    ("300 random operations", lambda c: randomOperations(c, 1)),
]


def checkHeap(heapClass):
    failures = 0
    for name, case in CASES:
        expected = outcome(lambda: case(ReferenceHeap))
        got = outcome(lambda: case(heapClass))
        if got != expected:
            failures += 1
            print(f"  FAIL {name}: expected {expected}, got {got}")
    print(f"{heapClass.__name__}: {len(CASES) - failures} of {len(CASES)} cases passed")
    return failures


if __name__ == "__main__":
    for heapClass in (MaxHeap, Heap):
        checkHeap(heapClass)
