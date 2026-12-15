import random

from redBlackTree import RedBlackTree, blackHeight, isRed


def checkRedBlack(operations=2000, seed=5):
    rng = random.Random(seed)
    tree = RedBlackTree()
    keys = set()
    for _ in range(operations):
        x = rng.randint(0, 3000)
        keys.add(x)
        tree.insert(x)
        if isRed(tree.root):
            raise ValueError("red root")
        blackHeight(tree.root)
    assert list(tree) == sorted(keys) and len(tree) == len(keys)
    print(f"RedBlackTree: {operations} random inserts, {len(keys)} keys, properties hold after every insert")


def checkOrders(n=1000):
    for name, keys in (("sorted", range(n)), ("reversed", range(n, 0, -1))):
        tree = RedBlackTree(keys)
        print(f"{name:>8} {n} keys: black height {blackHeight(tree.root)}")


if __name__ == "__main__":
    checkRedBlack()
    checkOrders()
