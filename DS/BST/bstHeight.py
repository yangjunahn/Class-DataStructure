import math
import random

from bst import BinarySearchTree, height, pathLength


def randomShape(n, trials, seed):
    rng = random.Random(seed)
    heights, depths = [], []
    for _ in range(trials):
        keys = list(range(n))
        rng.shuffle(keys)
        tree = BinarySearchTree(keys)
        heights.append(height(tree.root))
        depths.append(pathLength(tree.root) / n)
    return sum(heights) / trials, sum(depths) / trials


def sortedHeight(n):
    return height(BinarySearchTree(range(n)).root)


if __name__ == "__main__":
    print(f"{'n':>6} {'lowest':>7} {'random height':>14} {'random depth':>13} {'sorted height':>14}")
    for p in range(4, 15, 2):
        n = 2 ** p
        h, d = randomShape(n, 20, p)
        s = sortedHeight(n) if n <= 512 else "-"
        print(f"{n:>6} {math.ceil(math.log2(n + 1)):>7} {h:>14.1f} {d:>13.1f} {s:>14}")
