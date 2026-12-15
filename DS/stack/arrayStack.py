class ArrayStack:
    def __init__(self, capacity):
        self.items = [None] * capacity
        self.top = -1

    def isEmpty(self):
        return self.top == -1

    def isFull(self):
        return self.top == len(self.items) - 1

    def push(self, x):
        if self.isFull():
            raise OverflowError("stack overflow")
        self.top += 1
        self.items[self.top] = x

    def pop(self):
        if self.isEmpty():
            raise IndexError("stack underflow")
        x = self.items[self.top]
        self.items[self.top] = None
        self.top -= 1
        return x

    def peek(self):
        if self.isEmpty():
            raise IndexError("stack underflow")
        return self.items[self.top]

    def __len__(self):
        return self.top + 1


if __name__ == "__main__":
    s = ArrayStack(5)
    for x in "ABC":
        s.push(x)
    print(len(s), s.top, s.peek())
    print(s.pop(), s.pop(), len(s), s.top)
    for x in "BCDE":
        s.push(x)
    print(s.isFull(), s.top)
    try:
        s.push("F")
    except OverflowError as e:
        print(e)
    while not s.isEmpty():
        s.pop()
    try:
        s.pop()
    except IndexError as e:
        print(e)
