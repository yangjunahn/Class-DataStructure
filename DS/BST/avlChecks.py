import random

from avl import AVLTree, balanceOf, height
from bstChecks import checkTree


def violations(t):
    if t is None:
        return 0
    bad = abs(balanceOf(t)) > 1 or t.height != 1 + max(height(t.left), height(t.right))
    return bad + violations(t.left) + violations(t.right)


def checkBalance(treeClass, operations=2000, seed=3):
    rng = random.Random(seed)
    tree = treeClass()
    present = []
    worst = 0
    for _ in range(operations):
        if present and rng.random() < 0.4:
            tree.delete(present.pop(rng.randrange(len(present))))
        else:
            x = rng.randint(0, 500)
            if x not in present:
                present.append(x)
            tree.insert(x)
        worst += violations(tree.root)
    print(f"{treeClass.__name__}: {worst} nodes out of balance in {operations} random operations")


def tryTextbook():
    try:
        import AVLTree as textbook
        checkTree(textbook.AVLTree)
    except Exception as e:
        print(f"AVLTree.py (textbook): {type(e).__name__}: {e.args[0]}")


if __name__ == "__main__":
    checkTree(AVLTree)
    checkBalance(AVLTree)
    tryTextbook()
