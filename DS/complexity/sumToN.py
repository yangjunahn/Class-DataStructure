from timing import elapsed


def sumByFormula(n):
    return n * (n + 1) // 2


def sumByLoop(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def sumByDoubleLoop(n):
    total = 0
    for i in range(1, n + 1):
        for j in range(i):
            total += 1
    return total


if __name__ == "__main__":
    for n in (10 ** 3, 10 ** 4, 10 ** 5):
        print(n, sumByFormula(n), sumByLoop(n), sumByDoubleLoop(n) if n <= 10 ** 4 else "-")
    for n in (10 ** 3, 10 ** 4, 10 ** 5):
        line = f"n = {n:>6}  formula {elapsed(sumByFormula, n):.2e} s  loop {elapsed(sumByLoop, n):.2e} s"
        if n <= 10 ** 4:
            line += f"  double loop {elapsed(sumByDoubleLoop, n, repeat=1):.2e} s"
        print(line)
