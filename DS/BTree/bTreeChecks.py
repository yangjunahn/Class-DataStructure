import random

from bTree import BTree, fromLevels, height, inorder, levels

INSERT_START = [[7, 13, 25, 34], [1, 2, 3, 4, 6], [8, 10], [15, 17, 19, 20], [27, 28, 30, 33], [37, 38, 40, 41, 45]]
DELETE_START = [[15], [4, 8], [19, 22], [1, 2, 3], [5, 6, 7], [9, 10], [16, 18], [20, 21], [24, 25, 26]]


def checkTree(t, keys):
    depths = set()

    def walk(node, depth, low, high, isRoot):
        assert node.keys == sorted(node.keys)
        assert all(low < k < high for k in node.keys)
        assert len(node.keys) <= t.maxKeys
        assert isRoot or len(node.keys) >= t.minKeys
        if node.isLeaf():
            depths.add(depth)
            return
        assert len(node.children) == len(node.keys) + 1
        bounds = [low] + node.keys + [high]
        for i, child in enumerate(node.children):
            walk(child, depth + 1, bounds[i], bounds[i + 1], False)

    walk(t.root, 1, float("-inf"), float("inf"), True)
    assert len(depths) <= 1
    assert list(inorder(t.root)) == sorted(keys)


def show(t):
    return " / ".join(" ".join(str(node) for node in row) for row in levels(t.root))


def insertExample():
    t = fromLevels([[INSERT_START[0]], INSERT_START[1:]])
    for x in [9, 31, 5, 39, 23, 35, 36, 32]:
        t.insert(x)
        print(f"insert {x}: {show(t)}")
    return t


def deleteExample():
    t = fromLevels([[DELETE_START[0]], DELETE_START[1:3], DELETE_START[3:]])
    for x in [7, 4, 9]:
        t.delete(x)
        print(f"delete {x}: {show(t)}")
    return t


def randomChecks(rounds=200):
    rng = random.Random(2027)
    for _ in range(rounds):
        maxKeys = rng.choice([2, 3, 4, 5, 6, 9])
        t, keys = BTree(maxKeys), set()
        for _ in range(rng.randrange(1, 300)):
            x = rng.randrange(500)
            if rng.random() < 0.6:
                t.insert(x)
                keys.add(x)
            else:
                assert t.delete(x) == (x in keys)
                keys.discard(x)
            checkTree(t, keys)
            assert all(t.search(k) for k in keys)
    return rounds


if __name__ == "__main__":
    insertExample()
    deleteExample()
    print("random rounds:", randomChecks())
    t = BTree(5, range(1, 1001))
    print("keys 1..1000 in order, K = 5: height", height(t.root))
