from bst import BinarySearchTree, TreeNode, inorder


class AVLNode(TreeNode):
    def __init__(self, item, left=None, right=None):
        super().__init__(item, left, right)
        self.height = 1


def height(t):
    return 0 if t is None else t.height


def balanceOf(t):
    return height(t.left) - height(t.right)


def update(t):
    t.height = 1 + max(height(t.left), height(t.right))


class AVLTree(BinarySearchTree):
    def insertNode(self, t, x):
        if t is None:
            self.count += 1
            return AVLNode(x)
        return self.rebalance(super().insertNode(t, x))

    def deleteNode(self, t, x):
        return self.rebalance(super().deleteNode(t, x))

    def deleteMin(self, t):
        item, rest = super().deleteMin(t)
        return item, self.rebalance(rest)

    def rebalance(self, t):
        if t is None:
            return None
        update(t)
        if balanceOf(t) > 1:
            if balanceOf(t.left) < 0:
                t.left = self.rotateLeft(t.left)
            return self.rotateRight(t)
        if balanceOf(t) < -1:
            if balanceOf(t.right) > 0:
                t.right = self.rotateRight(t.right)
            return self.rotateLeft(t)
        return t

    def rotateLeft(self, t):
        r = t.right
        t.right = r.left
        r.left = t
        update(t)
        update(r)
        return r

    def rotateRight(self, t):
        l = t.left
        t.left = l.right
        l.right = t
        update(t)
        update(l)
        return l


if __name__ == "__main__":
    tree = AVLTree(range(1, 11))
    print("insert 1..10, inorder:", list(inorder(tree.root)))
    print("root:", tree.root.item, " height:", height(tree.root))
    for x in (4, 8, 1):
        tree.delete(x)
    print("delete 4, 8, 1:", list(tree), " root:", tree.root.item, " height:", height(tree.root))
