class Deleted:
    def __repr__(self):
        return "DELETED"


DELETED = Deleted()


def linearStep(x, i, m):
    return i


def quadraticStep(x, i, m):
    return i * i


def secondHash(x, m):
    return 1 + x % (m - 2)


def doubleStep(x, i, m):
    return i * secondHash(x, m)


def isPrime(k):
    return k >= 2 and all(k % d for d in range(2, int(k ** 0.5) + 1))


def nextPrime(k):
    while not isPrime(k):
        k += 1
    return k


class OpenAddressingHashTable:
    def __init__(self, m=13, step=linearStep, maxLoad=0.5):
        self.m = m
        self.step = step
        self.maxLoad = maxLoad
        self.table = [None] * m
        self.n = 0

    def slots(self, x):
        for i in range(self.m):
            yield (x % self.m + self.step(x, i, self.m)) % self.m

    def find(self, x):
        for count, slot in enumerate(self.slots(x), 1):
            if self.table[slot] is None:
                return None, count
            if self.table[slot] == x:
                return slot, count
        return None, self.m

    def search(self, x):
        return self.find(x)[0] is not None

    def insert(self, x):
        if self.search(x):
            return False
        if self.n + 1 > self.maxLoad * self.m:
            self.rehash(nextPrime(2 * self.m))
        for slot in self.slots(x):
            if self.table[slot] is None or self.table[slot] is DELETED:
                self.table[slot] = x
                self.n += 1
                return True
        raise OverflowError(f"no free slot for {x}")

    def delete(self, x):
        slot = self.find(x)[0]
        if slot is None:
            return False
        self.table[slot] = DELETED
        self.n -= 1
        return True

    def rehash(self, m):
        keys = [x for x in self.table if x is not None and x is not DELETED]
        self.m = m
        self.table = [None] * m
        self.n = 0
        for x in keys:
            self.insert(x)

    def loadFactor(self):
        return self.n / self.m
