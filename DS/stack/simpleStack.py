class Stack:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        if not self.items:
            raise IndexError("stack underflow")
        return self.items.pop()

    def peek(self):
        if not self.items:
            raise IndexError("stack underflow")
        return self.items[-1]

    def isEmpty(self):
        return not self.items

    def __len__(self):
        return len(self.items)


if __name__ == "__main__":
    s = Stack()
    for x in (15, 20, 30, 10):
        s.push(x)
    print(s.pop(), s.peek(), len(s))
