class ListNode:
    def __init__(self, item, next=None):
        self.item = item
        self.next = next


class LinkedList:
    def __init__(self):
        self.head = ListNode(None)
        self.count = 0

    def getNode(self, i):
        curr = self.head
        for _ in range(i + 1):
            curr = curr.next
        return curr

    def insert(self, i, x):
        if not 0 <= i <= self.count:
            raise IndexError("list index out of range")
        prev = self.getNode(i - 1)
        prev.next = ListNode(x, prev.next)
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
        prev = self.getNode(i - 1)
        curr = prev.next
        prev.next = curr.next
        self.count -= 1
        return curr.item

    def remove(self, x):
        prev = self.head
        while prev.next is not None:
            if prev.next.item == x:
                prev.next = prev.next.next
                self.count -= 1
                return
            prev = prev.next
        raise ValueError(f"{x} is not in list")

    def get(self, i):
        if i < 0:
            i += self.count
        if not 0 <= i < self.count:
            raise IndexError("list index out of range")
        return self.getNode(i).item

    def index(self, x):
        for i, item in enumerate(self):
            if item == x:
                return i
        raise ValueError(f"{x} is not in list")

    def reverse(self):
        prev = None
        curr = self.head.next
        while curr is not None:
            following = curr.next
            curr.next = prev
            prev = curr
            curr = following
        self.head.next = prev

    def clear(self):
        self.head.next = None
        self.count = 0

    def isEmpty(self):
        return self.count == 0

    def __len__(self):
        return self.count

    def __iter__(self):
        curr = self.head.next
        while curr is not None:
            yield curr.item
            curr = curr.next


if __name__ == "__main__":
    a = LinkedList()
    for x in (10, 17, 33):
        a.append(x)
    a.insert(0, 5)
    a.insert(2, 25)
    print(list(a), len(a))
    print(a.pop(0), a.pop(), a.pop(1), list(a))
    a.remove(17)
    print(list(a), a.get(0), a.index(10))
    for x in (40, 50):
        a.append(x)
    a.reverse()
    print(list(a))
    try:
        a.remove(99)
    except ValueError as e:
        print(e)
    a.clear()
    try:
        a.pop()
    except IndexError as e:
        print(e)
