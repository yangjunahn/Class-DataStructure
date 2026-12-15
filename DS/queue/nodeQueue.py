class Node:
    def __init__(self, item, next=None):
        self.item = item
        self.next = next


class NodeQueue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.count = 0

    def enqueue(self, x):
        node = Node(x)
        if self.rear is None:
            self.front = node
        else:
            self.rear.next = node
        self.rear = node
        self.count += 1

    def dequeue(self):
        if self.front is None:
            raise IndexError("queue is empty")
        x = self.front.item
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self.count -= 1
        return x

    def peek(self):
        if self.front is None:
            raise IndexError("queue is empty")
        return self.front.item

    def isEmpty(self):
        return self.front is None

    def __len__(self):
        return self.count


if __name__ == "__main__":
    q = NodeQueue()
    for x in (10, 20, 30):
        q.enqueue(x)
    print(q.dequeue(), q.peek(), len(q))
    q.dequeue()
    q.dequeue()
    print(q.isEmpty(), q.front, q.rear)
    q.enqueue(40)
    print(q.peek(), q.front is q.rear)
    try:
        q.dequeue()
        q.dequeue()
    except IndexError as e:
        print(e)
