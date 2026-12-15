import math
import random

from avl import AVLTree, height
from bst import BinarySearchTree
from bst import height as bstHeight
from redBlackTree import RedBlackTree, rbHeight


def heights(keys):
    keys = list(keys)
    bst = bstHeight(BinarySearchTree(keys).root) if len(keys) <= 512 else None
    return bst, height(AVLTree(keys).root), rbHeight(RedBlackTree(keys).root)


if __name__ == "__main__":
    print(f"{'n':>6} {'lowest':>7} | sorted: {'BST':>5} {'AVL':>4} {'RB':>4} | random: {'BST':>4} {'AVL':>4} {'RB':>4}")
    for p in range(4, 15, 2):
        n = 2 ** p
        keys = list(range(n))
        sb, sa, sr = heights(keys)
        random.Random(p).shuffle(keys)
        rb_ = bstHeight(BinarySearchTree(keys).root)
        _, ra, rr = heights(keys)
        print(f"{n:>6} {math.ceil(math.log2(n + 1)):>7} | {str(sb or '-'):>13} {sa:>4} {sr:>4} | {rb_:>12} {ra:>4} {rr:>4}")
