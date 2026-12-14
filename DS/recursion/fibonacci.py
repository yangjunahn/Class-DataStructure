def fib(n):
    if n <= 2:
        return 1
    return fib(n - 1) + fib(n - 2)


def fibIter(n):
    a, b = 1, 1
    for _ in range(n - 2):
        a, b = b, a + b
    return b


def fibMemo(n, memo=None):
    if memo is None:
        memo = {}
    if n <= 2:
        return 1
    if n not in memo:
        memo[n] = fibMemo(n - 1, memo) + fibMemo(n - 2, memo)
    return memo[n]


if __name__ == "__main__":
    print([fib(n) for n in range(1, 11)])
    print(fibIter(100))
    print(fibMemo(100))
