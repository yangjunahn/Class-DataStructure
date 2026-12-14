import time

from fibonacci import fib, fibIter


def elapsed(func, n, repeat=1):
    start = time.perf_counter()
    for _ in range(repeat):
        func(n)
    return (time.perf_counter() - start) / repeat


if __name__ == "__main__":
    for n in (25, 30, 35, 40):
        print(f"fib({n}): {elapsed(fib, n):.4f} s")
    print(f"fibIter(100): {elapsed(fibIter, 100, 10000) * 1e6:.2f} us")
