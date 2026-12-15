import time

from linkedList import LinkedList


def elapsed(task, repeat=3):
    best = float("inf")
    for _ in range(repeat):
        start = time.perf_counter()
        task()
        best = min(best, time.perf_counter() - start)
    return best


def insertFront(make, n):
    def task():
        a = make()
        for x in range(n):
            a.insert(0, x)
    return task


def getMiddle(read, n, times=200):
    def task():
        for _ in range(times):
            read(n // 2)
    return task


def filledLinkedList(n):
    a = LinkedList()
    for x in range(n):
        a.insert(0, x)
    return a


def measure(sizes):
    rows = []
    for n in sizes:
        array = list(range(n))
        linked = filledLinkedList(n)
        rows.append((n,
                     elapsed(insertFront(list, n)),
                     elapsed(insertFront(LinkedList, n)),
                     elapsed(getMiddle(array.__getitem__, n)),
                     elapsed(getMiddle(linked.get, n))))
    return rows


if __name__ == "__main__":
    for n, listInsert, linkedInsert, listGet, linkedGet in measure([10000, 20000, 40000, 80000]):
        print(f"{n:6d} insert(0) list {listInsert:.4f} s, linked {linkedInsert:.4f} s | "
              f"get(n//2) x200 list {listGet * 1e6:.0f} us, linked {linkedGet * 1e3:.1f} ms")
