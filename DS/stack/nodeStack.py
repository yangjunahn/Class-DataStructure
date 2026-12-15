class Node:
    def __init__(self, item, next=None):
        self.item = item
        self.next = next


class NodeStack:
    def __init__(self):
        self.top = None
        self.count = 0

    def push(self, x):
        self.top = Node(x, self.top)
        self.count += 1

    def pop(self):
        if self.top is None:
            raise IndexError("stack underflow")
        x = self.top.item
        self.top = self.top.next
        self.count -= 1
        return x

    def peek(self):
        if self.top is None:
            raise IndexError("stack underflow")
        return self.top.item

    def isEmpty(self):
        return self.top is None

    def __len__(self):
        return self.count


if __name__ == "__main__":
    s = NodeStack()
    for x in (10, 20, 30):
        s.push(x)
    print(s.pop(), s.peek(), len(s))
    s.pop()
    s.pop()
    print(s.isEmpty())
    try:
        s.pop()
    except IndexError as e:
        print(e)
