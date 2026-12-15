class BidirectNode:
    def __init__(self, item, prev=None, next=None):
        self.item = item
        self.prev = prev
        self.next = next


class DoublyLinkedList:
    def __init__(self):
        self.head = BidirectNode(None)
        self.head.prev = self.head
        self.head.next = self.head
        self.count = 0

    def getNode(self, i):
        curr = self.head
        if i < self.count // 2:
            for _ in range(i + 1):
                curr = curr.next
        else:
            for _ in range(self.count - i):
                curr = curr.prev
        return curr

    def insert(self, i, x):
        if not 0 <= i <= self.count:
            raise IndexError("list index out of range")
        prev = self.getNode(i - 1)
        node = BidirectNode(x, prev, prev.next)
        prev.next.prev = node
        prev.next = node
        self.count += 1

    def append(self, x):
        self.insert(self.count, x)

    def pop(self, i=-1):
        if self.count == 0:
            raise IndexError("pop from empty list")
        if i < 0:
            i += self.count
        if not 0 <= i < self.count:
            raise IndexError("pop index out of range")
        curr = self.getNode(i)
        curr.prev.next = curr.next
        curr.next.prev = curr.prev
        self.count -= 1
        return curr.item

    def remove(self, x):
        curr = self.head.next
        while curr is not self.head:
            if curr.item == x:
                curr.prev.next = curr.next
                curr.next.prev = curr.prev
                self.count -= 1
                return
            curr = curr.next
        raise ValueError(f"{x} is not in list")

    def __len__(self):
        return self.count

    def __iter__(self):
        curr = self.head.next
        while curr is not self.head:
            yield curr.item
            curr = curr.next

    def __reversed__(self):
        curr = self.head.prev
        while curr is not self.head:
            yield curr.item
            curr = curr.prev


if __name__ == "__main__":
    a = DoublyLinkedList()
    for x in (10, 17, 33):
        a.append(x)
    a.insert(0, 5)
    a.insert(2, 25)
    print(list(a), list(reversed(a)))
    print(a.pop(0), a.pop(), a.pop(1), list(a))
    a.remove(10)
    print(list(a), len(a), a.head.next is a.head.prev)
    a.pop()
    print(list(a), a.head.next is a.head)
