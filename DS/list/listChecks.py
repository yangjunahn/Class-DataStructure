from circularList import CircularLinkedList
from doublyList import DoublyLinkedList
from linkedList import LinkedList


def filled(listClass, values):
    a = listClass()
    for x in values:
        a.append(x)
    return a


def outcome(action):
    try:
        return action()
    except Exception as e:
        return type(e).__name__


def popAll(listClass, values, i):
    a = filled(listClass, values)
    taken = a.pop(i)
    return taken, list(a), len(a)


def insertAt(listClass, values, i, x):
    a = filled(listClass, values)
    a.insert(i, x)
    return list(a), len(a)


def removeFrom(listClass, values, x):
    a = filled(listClass, values)
    a.remove(x)
    return list(a), len(a)


def appendAfterPop(listClass):
    a = filled(listClass, [1])
    a.pop()
    a.append(2)
    a.append(3)
    return list(a), len(a)


CASES = [
    ("pop from empty", lambda c: popAll(c, [], -1)),
    ("pop the only item", lambda c: popAll(c, [7], -1)),
    ("pop(0) of the only item", lambda c: popAll(c, [7], 0)),
    ("pop front", lambda c: popAll(c, [1, 2, 3], 0)),
    ("pop back", lambda c: popAll(c, [1, 2, 3], -1)),
    ("pop out of range", lambda c: popAll(c, [1, 2, 3], 3)),
    ("insert into empty", lambda c: insertAt(c, [], 0, 9)),
    ("insert front", lambda c: insertAt(c, [1, 2], 0, 9)),
    ("insert back", lambda c: insertAt(c, [1, 2], 2, 9)),
    ("remove front", lambda c: removeFrom(c, [1, 2, 3], 1)),
    ("remove back", lambda c: removeFrom(c, [1, 2, 3], 3)),
    ("remove missing", lambda c: removeFrom(c, [1, 2, 3], 9)),
    ("append after emptying", appendAfterPop),
]


def checkList(listClass):
    failures = 0
    for name, case in CASES:
        expected = outcome(lambda: case(list))
        got = outcome(lambda: case(listClass))
        if got != expected:
            failures += 1
            print(f"  FAIL {name}: expected {expected}, got {got}")
    print(f"{listClass.__name__}: {len(CASES) - failures} of {len(CASES)} cases passed")
    return failures


if __name__ == "__main__":
    for listClass in (LinkedList, CircularLinkedList, DoublyLinkedList):
        checkList(listClass)
