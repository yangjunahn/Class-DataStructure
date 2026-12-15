class CircularQueue:
    def __init__(self, size):
        self.items = [None] * size
        self.front = 0
        self.rear = 0

    def isEmpty(self):
        return self.front == self.rear

    def isFull(self):
        return (self.rear + 1) % len(self.items) == self.front

    def enqueue(self, x):
        if self.isFull():
            raise OverflowError("queue is full")
        self.rear = (self.rear + 1) % len(self.items)
        self.items[self.rear] = x

    def dequeue(self):
        if self.isEmpty():
            raise IndexError("queue is empty")
        self.front = (self.front + 1) % len(self.items)
        x = self.items[self.front]
        self.items[self.front] = None
        return x

    def peek(self):
        if self.isEmpty():
            raise IndexError("queue is empty")
        return self.items[(self.front + 1) % len(self.items)]

    def __len__(self):
        return (self.rear - self.front) % len(self.items)

    def toList(self):
        size = len(self.items)
        first = self.front + 1
        return [self.items[(first + i) % size] for i in range(len(self))]


class CircularDeque(CircularQueue):
    def addRear(self, x):
        self.enqueue(x)

    def deleteFront(self):
        return self.dequeue()

    def getFront(self):
        return self.peek()

    def addFront(self, x):
        if self.isFull():
            raise OverflowError("deque is full")
        self.items[self.front] = x
        self.front = (self.front - 1) % len(self.items)

    def deleteRear(self):
        if self.isEmpty():
            raise IndexError("deque is empty")
        x = self.items[self.rear]
        self.items[self.rear] = None
        self.rear = (self.rear - 1) % len(self.items)
        return x

    def getRear(self):
        if self.isEmpty():
            raise IndexError("deque is empty")
        return self.items[self.rear]


if __name__ == "__main__":
    q = CircularQueue(8)
    print(q.isEmpty(), len(q), q.toList())
    try:
        q.dequeue()
    except IndexError as e:
        print(e)
    q.enqueue("A")
    print(q.peek(), len(q), q.dequeue(), q.isEmpty())
    for x in "ABCDEFG":
        q.enqueue(x)
    print(q.isFull(), len(q), q.front, q.rear)
    try:
        q.enqueue("H")
    except OverflowError as e:
        print(e)
    print(q.dequeue(), q.dequeue(), q.dequeue())
    for x in "HIJ":
        q.enqueue(x)
    print(q.toList(), q.front, q.rear, len(q))

    d = CircularDeque(10)
    for i in range(1, 10):
        if i % 2:
            d.addFront(i)
        else:
            d.addRear(i)
    print(d.toList())
    d.deleteFront()
    d.deleteRear()
    d.deleteFront()
    print(d.toList(), d.getFront(), d.getRear())
