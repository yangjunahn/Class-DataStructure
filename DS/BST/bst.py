class TreeNode:
    def __init__(self, item, left=None, right=None):
        self.item = item
        self.left = left
        self.right = right


class BinarySearchTree:
    def __init__(self, items=()):
        self.root = None
        self.count = 0
        for x in items:
            self.insert(x)

    def __len__(self):
        return self.count

    def __iter__(self):
        return inorder(self.root)

    def isEmpty(self):
        return self.root is None

    def search(self, x):
        return self.searchNode(self.root, x)

    def searchNode(self, t, x):
        if t is None or t.item == x:
            return t
        if x < t.item:
            return self.searchNode(t.left, x)
        return self.searchNode(t.right, x)

    def insert(self, x):
        self.root = self.insertNode(self.root, x)

    def insertNode(self, t, x):
        if t is None:
            self.count += 1
            return TreeNode(x)
        if x < t.item:
            t.left = self.insertNode(t.left, x)
        elif x > t.item:
            t.right = self.insertNode(t.right, x)
        return t

    def delete(self, x):
        self.root = self.deleteNode(self.root, x)
        self.count -= 1

    def deleteNode(self, t, x):
        if t is None:
            raise KeyError(x)
        if x < t.item:
            t.left = self.deleteNode(t.left, x)
        elif x > t.item:
            t.right = self.deleteNode(t.right, x)
        else:
            return self.removeRoot(t)
        return t

    def removeRoot(self, t):
        if t.left is None:
            return t.right
        if t.right is None:
            return t.left
        t.item, t.right = self.deleteMin(t.right)
        return t

    def deleteMin(self, t):
        if t.left is None:
            return t.item, t.right
        item, t.left = self.deleteMin(t.left)
        return item, t


def preorder(t):
    if t is not None:
        yield t.item
        yield from preorder(t.left)
        yield from preorder(t.right)


def inorder(t):
    if t is not None:
        yield from inorder(t.left)
        yield t.item
        yield from inorder(t.right)


def postorder(t):
    if t is not None:
        yield from postorder(t.left)
        yield from postorder(t.right)
        yield t.item


def size(t):
    if t is None:
        return 0
    return 1 + size(t.left) + size(t.right)


def height(t):
    if t is None:
        return 0
    return 1 + max(height(t.left), height(t.right))


def pathLength(t, depth=1):
    if t is None:
        return 0
    return depth + pathLength(t.left, depth + 1) + pathLength(t.right, depth + 1)


if __name__ == "__main__":
    tree = BinarySearchTree([40, 10, 55, 7, 20, 70, 17])
    print("preorder: ", list(preorder(tree.root)))
    print("inorder:  ", list(inorder(tree.root)))
    print("postorder:", list(postorder(tree.root)))
    print("search(20):", tree.search(20).item, " search(60):", tree.search(60))
    print("size, height, IPL:", size(tree.root), height(tree.root), pathLength(tree.root))
    tree.delete(10)
    print("delete(10):", list(tree), len(tree))
