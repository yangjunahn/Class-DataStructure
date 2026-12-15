from linkedList import ListNode


class CircularLinkedList:
    def __init__(self):
        self.tail = ListNode(None)
        self.tail.next = self.tail
        self.count = 0

    def getNode(self, i):
        curr = self.tail.next
        for _ in range(i + 1):
            curr = curr.next
        return curr

    def insert(self, i, x):
        if not 0 <= i <= self.count:
            raise IndexError("list index out of range")
        prev = self.getNode(i - 1)
        node = ListNode(x, prev.next)
        prev.next = node
        if i == self.count:
            self.tail = node
        self.count += 1

    def append(self, x):
        node = ListNode(x, self.tail.next)
        self.tail.next = node
        self.tail = node
        self.count += 1

    def pop(self, i=-1):
        if self.count == 0:
            raise IndexError("pop from empty list")
        if i < 0:
            i += self.count
        if not 0 <= i < self.count:
            raise IndexError("pop index out of range")
        prev = self.getNode(i - 1)
        curr = prev.next
        prev.next = curr.next
        if curr is self.tail:
            self.tail = prev
        self.count -= 1
        return curr.item

    def remove(self, x):
        prev = self.tail.next
        for _ in range(self.count):
            if prev.next.item == x:
                if prev.next is self.tail:
                    self.tail = prev
                prev.next = prev.next.next
                self.count -= 1
                return
            prev = prev.next
        raise ValueError(f"{x} is not in list")

    def __len__(self):
        return self.count

    def __iter__(self):
        dummy = self.tail.next
        curr = dummy.next
        while curr is not dummy:
            yield curr.item
            curr = curr.next


if __name__ == "__main__":
    a = CircularLinkedList()
    for x in (10, 17, 33):
        a.append(x)
    a.insert(0, 5)
    print(list(a), a.tail.item, a.tail.next.next.item)
    print(a.pop(), a.tail.item, a.pop(0), list(a))
    a.remove(17)
    print(list(a), a.tail.item)
    a.pop()
    print(list(a), len(a), a.tail is a.tail.next)
