class ChainingHashTable:
    def __init__(self, m=13):
        self.m = m
        self.table = [[] for _ in range(m)]
        self.n = 0

    def slotOf(self, x):
        return x % self.m

    def search(self, x):
        return x in self.table[self.slotOf(x)]

    def insert(self, x):
        chain = self.table[self.slotOf(x)]
        if x in chain:
            return False
        chain.append(x)
        self.n += 1
        return True

    def delete(self, x):
        chain = self.table[self.slotOf(x)]
        if x not in chain:
            return False
        chain.remove(x)
        self.n -= 1
        return True

    def loadFactor(self):
        return self.n / self.m

    def comparisons(self, x):
        chain = self.table[self.slotOf(x)]
        return chain.index(x) + 1 if x in chain else len(chain)
