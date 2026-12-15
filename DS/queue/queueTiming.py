import time
from collections import deque


def drainList(n):
    items = list(range(n))
    while items:
        items.pop(0)


def drainDeque(n):
    items = deque(range(n))
    while items:
        items.popleft()


def elapsed(func, n, repeat=3):
    best = float("inf")
    for _ in range(repeat):
        start = time.perf_counter()
        func(n)
        best = min(best, time.perf_counter() - start)
    return best


if __name__ == "__main__":
    for n in (10 ** 4, 2 * 10 ** 4, 4 * 10 ** 4, 8 * 10 ** 4):
        print(f"n = {n:>6}  list.pop(0) {elapsed(drainList, n):.4f} s  deque.popleft() {elapsed(drainDeque, n):.4f} s")
