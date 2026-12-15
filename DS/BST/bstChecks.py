import random

from binarySearchTree import BinarySearchTree as TextbookTree
from bst import BinarySearchTree

KEYS = range(-5, 100)
BASE = [40, 20, 60, 10, 30, 50, 70, 25, 35, 27, 33]


class ReferenceTree:
    def __init__(self):
        self.items = set()

    def insert(self, x):
        self.items.add(x)

    def delete(self, x):
        self.items.remove(x)

    def search(self, x):
        return x if x in self.items else None

    def isEmpty(self):
        return not self.items

    def __iter__(self):
        return iter(sorted(self.items))


def outcome(action):
    try:
        return action()
    except Exception as e:
        return type(e).__name__


def contents(tree):
    return [x for x in KEYS if tree.search(x) is not None], tree.isEmpty()


def build(treeClass, values):
    tree = treeClass()
    for x in values:
        tree.insert(x)
    return tree


def deleteFrom(treeClass, values, *targets):
    tree = build(treeClass, values)
    for x in targets:
        tree.delete(x)
    return contents(tree)


def refillAfterEmpty(treeClass):
    tree = build(treeClass, [5])
    tree.delete(5)
    tree.insert(8)
    tree.insert(3)
    return contents(tree)


def randomOperations(treeClass, seed):
    rng = random.Random(seed)
    tree = treeClass()
    present = []
    for _ in range(300):
        if present and rng.random() < 0.4:
            x = present.pop(rng.randrange(len(present)))
            tree.delete(x)
        else:
            x = rng.randint(0, 60)
            if x not in present:
                present.append(x)
            tree.insert(x)
    return list(tree)


CASES = [
    ("search in empty tree", lambda c: contents(c())),
    ("delete from empty tree", lambda c: deleteFrom(c, [], 7)),
    ("delete the only item", lambda c: deleteFrom(c, [7], 7)),
    ("delete a leaf", lambda c: deleteFrom(c, BASE, 10)),
    ("delete node with left child only", lambda c: deleteFrom(c, BASE, 35)),
    ("delete node with right child only", lambda c: deleteFrom(c, BASE, 25)),
    ("delete node with two children", lambda c: deleteFrom(c, BASE, 20)),
    ("delete the root", lambda c: deleteFrom(c, BASE, 40)),
    ("delete missing key", lambda c: deleteFrom(c, BASE, 99)),
    ("insert duplicates then delete", lambda c: deleteFrom(c, [5, 5, 5], 5)),
    ("delete all keys", lambda c: deleteFrom(c, BASE, *BASE)),
    ("insert after emptying", refillAfterEmpty),
    ("inorder after 300 random operations", lambda c: randomOperations(c, 1)),
]


def checkTree(treeClass):
    failures = 0
    for name, case in CASES:
        expected = outcome(lambda: case(ReferenceTree))
        got = outcome(lambda: case(treeClass))
        if got != expected:
            failures += 1
            print(f"  FAIL {name}: expected {expected}, got {got}")
    print(f"{treeClass.__module__}.{treeClass.__name__}: {len(CASES) - failures} of {len(CASES)} cases passed")
    return failures


if __name__ == "__main__":
    for treeClass in (BinarySearchTree, TextbookTree):
        checkTree(treeClass)
