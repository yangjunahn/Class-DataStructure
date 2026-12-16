import importlib
import multiprocessing
import random
import sys
import time


def cases(n=2000, seed=2027):
    rng = random.Random(seed)
    return {"빈 리스트": [], "원소 1개": [5], "무작위": [rng.randrange(n) for _ in range(n)],
            "정렬됨": list(range(n)), "역순": list(range(n, 0, -1)), "모두 같음": [7] * n,
            "값 3종류": [rng.randrange(3) for _ in range(n)], "실수": [rng.uniform(-1, 1) for _ in range(n)]}


def runCase(module, name, keys, queue):
    sort = getattr(importlib.import_module(module), name)
    a = keys[:]
    start = time.perf_counter()
    try:
        result = sort(a)
    except Exception as e:
        queue.put((type(e).__name__, None, ""))
        return
    seconds = time.perf_counter() - start
    out = a if result is None else result
    place = "제자리" if result is None or result is a else "새 리스트"
    queue.put(("맞음" if out == sorted(keys) else "틀림", seconds, place))


def testSort(module, name, limit=5.0):
    for label, keys in cases().items():
        queue = multiprocessing.Queue()
        p = multiprocessing.Process(target=runCase, args=(module, name, keys, queue))
        p.start()
        p.join(limit)
        if p.is_alive():
            p.terminate()
            print(f"{label:6s} {limit:.0f}초 안에 끝나지 않음")
            continue
        status, seconds, place = queue.get()
        shown = f"{seconds * 1000:8.1f} ms  {place}" if seconds is not None else ""
        print(f"{label:6s} {status:14s} {shown}")


if __name__ == "__main__":
    testSort(sys.argv[1], sys.argv[2])
