class RBNode:
    def __init__(self, item, parent=None):
        self.item = item
        self.red = True
        self.left = None
        self.right = None
        self.parent = parent


def isRed(t):
    return t is not None and t.red


def blackHeight(t):
    if t is None:
        return 1
    left, right = blackHeight(t.left), blackHeight(t.right)
    if left != right:
        raise ValueError(f"black heights differ below {t.item}")
    if t.red and (isRed(t.left) or isRed(t.right)):
        raise ValueError(f"red node {t.item} has a red child")
    return left + (0 if t.red else 1)


def rbHeight(t):
    return 0 if t is None else 1 + max(rbHeight(t.left), rbHeight(t.right))


class RedBlackTree:
    def __init__(self, items=()):
        self.root = None
        self.count = 0
        for x in items:
            self.insert(x)

    def __len__(self):
        return self.count

    def __iter__(self):
        stack, t = [], self.root
        while stack or t is not None:
            while t is not None:
                stack.append(t)
                t = t.left
            t = stack.pop()
            yield t.item
            t = t.right

    def isEmpty(self):
        return self.root is None

    def search(self, x):
        t = self.root
        while t is not None and t.item != x:
            t = t.left if x < t.item else t.right
        return t

    def insert(self, x):
        parent, t = None, self.root
        while t is not None:
            if x == t.item:
                return
            parent, t = t, (t.left if x < t.item else t.right)
        node = RBNode(x, parent)
        if parent is None:
            self.root = node
        elif x < parent.item:
            parent.left = node
        else:
            parent.right = node
        self.count += 1
        self.fixInsert(node)

    def fixInsert(self, x):
        while x is not self.root and x.parent.red:
            p = x.parent
            p2 = p.parent
            s = p2.right if p is p2.left else p2.left
            if isRed(s):
                p.red = s.red = False
                p2.red = True
                x = p2
                continue
            if p is p2.left:
                if x is p.right:
                    self.rotateLeft(p)
                    p = x
                self.rotateRight(p2)
            else:
                if x is p.left:
                    self.rotateRight(p)
                    p = x
                self.rotateLeft(p2)
            p.red = False
            p2.red = True
            break
        self.root.red = False

    def replace(self, old, new):
        new.parent = old.parent
        if old.parent is None:
            self.root = new
        elif old is old.parent.left:
            old.parent.left = new
        else:
            old.parent.right = new

    def rotateLeft(self, t):
        r = t.right
        t.right = r.left
        if r.left is not None:
            r.left.parent = t
        self.replace(t, r)
        r.left = t
        t.parent = r

    def rotateRight(self, t):
        l = t.left
        t.left = l.right
        if l.right is not None:
            l.right.parent = t
        self.replace(t, l)
        l.right = t
        t.parent = l


if __name__ == "__main__":
    tree = RedBlackTree(range(1, 11))
    print("insert 1..10:", list(tree))
    print("root:", tree.root.item, " height:", rbHeight(tree.root), " black height:", blackHeight(tree.root))
    print("red nodes:", [x for x in tree if tree.search(x).red])
