def factIter(n):
    result = 1
    for i in range(2, n + 1):
        result = i * result
    return result


def fact(n):
    if n == 0:
        return 1
    return n * fact(n - 1)


if __name__ == "__main__":
    print([fact(n) for n in range(8)])
    print(all(fact(n) == factIter(n) for n in range(30)))
