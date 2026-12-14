def seq(n):
    if n == 1:
        return 1
    return seq(n - 1) + 3


if __name__ == "__main__":
    print([seq(n) for n in range(1, 11)])
