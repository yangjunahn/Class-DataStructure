class DynamicArray:
    def __init__(self):
        self.capacity = 1
        self.count = 0
        self.items = [None] * self.capacity
        self.copies = 0

    def resize(self, capacity):
        items = [None] * capacity
        for i in range(self.count):
            items[i] = self.items[i]
        self.copies += self.count
        self.items = items
        self.capacity = capacity

    def append(self, x):
        if self.count == self.capacity:
            self.resize(2 * self.capacity)
        self.items[self.count] = x
        self.count += 1

    def insert(self, i, x):
        if not 0 <= i <= self.count:
            raise IndexError("list index out of range")
        if self.count == self.capacity:
            self.resize(2 * self.capacity)
        for j in range(self.count, i, -1):
            self.items[j] = self.items[j - 1]
        self.items[i] = x
        self.count += 1

    def pop(self, i=-1):
        if self.count == 0:
            raise IndexError("pop from empty list")
        if i < 0:
            i += self.count
        if not 0 <= i < self.count:
            raise IndexError("pop index out of range")
        x = self.items[i]
        for j in range(i, self.count - 1):
            self.items[j] = self.items[j + 1]
        self.count -= 1
        self.items[self.count] = None
        return x

    def get(self, i):
        if i < 0:
            i += self.count
        if not 0 <= i < self.count:
            raise IndexError("list index out of range")
        return self.items[i]

    def __len__(self):
        return self.count

    def __iter__(self):
        for i in range(self.count):
            yield self.items[i]


if __name__ == "__main__":
    a = DynamicArray()
    for n in range(1, 1025):
        a.append(n)
        if n in (1, 2, 3, 5, 9, 17, 100, 1000, 1024):
            print(f"n = {n:>4}  capacity = {a.capacity:>4}  copies = {a.copies:>4}  copies / n = {a.copies / n:.2f}")
    a.append(1025)
    print(f"n = 1025  capacity = {a.capacity}  copies = {a.copies}  copies / n = {a.copies / 1025:.2f}")
    b = DynamicArray()
    for x in (10, 35, 40, 17):
        b.append(x)
    b.insert(0, 77)
    print(list(b), b.pop(0), b.pop(), list(b), b.get(-1))
