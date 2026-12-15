import random

from samples import sample2, sample3
from timing import elapsed, slope


def measure(func, sizes):
    times = []
    for n in sizes:
        A = [random.randint(0, 99) for _ in range(n)]
        times.append(elapsed(func, A))
    return times


if __name__ == "__main__":
    linearSizes = [10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6]
    quadraticSizes = [100, 300, 1000, 3000]
    for func, sizes in ((sample2, linearSizes), (sample3, quadraticSizes)):
        times = measure(func, sizes)
        for n, t in zip(sizes, times):
            print(f"{func.__name__}  n = {n:>8}  {t:.6f} s")
        print(f"{func.__name__}  slope = {slope(sizes, times):.2f}")
