class BTreeNode:
    def __init__(self, keys=None, children=None):
        self.keys = list(keys or [])
        self.children = list(children or [])

    def isLeaf(self):
        return not self.children


class BTree:
    def __init__(self, maxKeys=5, items=()):
        self.maxKeys = maxKeys
        self.minKeys = maxKeys // 2
        self.root = BTreeNode()
        for x in items:
            self.insert(x)

    def search(self, x):
        t = self.root
        while True:
            i = position(t.keys, x)
            if i < len(t.keys) and t.keys[i] == x:
                return True
            if t.isLeaf():
                return False
            t = t.children[i]

    def pathTo(self, x):
        path = []
        t = self.root
        while True:
            i = position(t.keys, x)
            path.append((t, i))
            if i < len(t.keys) and t.keys[i] == x or t.isLeaf():
                return path
            t = t.children[i]

    def insert(self, x):
        path = self.pathTo(x)
        leaf, i = path[-1]
        if i < len(leaf.keys) and leaf.keys[i] == x:
            return
        leaf.keys.insert(i, x)
        self.clearOverflow(path)

    def clearOverflow(self, path):
        while path:
            node, _ = path.pop()
            if len(node.keys) <= self.maxKeys:
                return
            if not path:
                self.splitRoot()
                return
            parent, i = path[-1]
            if self.shareWithSibling(parent, i):
                return
            self.split(parent, i)

    def shareWithSibling(self, parent, i):
        node = parent.children[i]
        if i > 0 and len(parent.children[i - 1].keys) < self.maxKeys:
            left = parent.children[i - 1]
            left.keys.append(parent.keys[i - 1])
            parent.keys[i - 1] = node.keys.pop(0)
            if node.children:
                left.children.append(node.children.pop(0))
            return True
        if i + 1 < len(parent.children) and len(parent.children[i + 1].keys) < self.maxKeys:
            right = parent.children[i + 1]
            right.keys.insert(0, parent.keys[i])
            parent.keys[i] = node.keys.pop()
            if node.children:
                right.children.insert(0, node.children.pop())
            return True
        return False

    def halves(self, node):
        mid = len(node.keys) // 2
        right = BTreeNode(node.keys[mid + 1:], node.children[mid + 1:])
        up = node.keys[mid]
        node.keys, node.children = node.keys[:mid], node.children[:mid + 1]
        return up, right

    def split(self, parent, i):
        up, right = self.halves(parent.children[i])
        parent.keys.insert(i, up)
        parent.children.insert(i + 1, right)

    def splitRoot(self):
        left = self.root
        up, right = self.halves(left)
        self.root = BTreeNode([up], [left, right])

    def delete(self, x):
        path = self.pathTo(x)
        node, i = path[-1]
        if i >= len(node.keys) or node.keys[i] != x:
            return False
        if not node.isLeaf():
            t = node.children[i + 1]
            path[-1] = (node, i + 1)
            while True:
                path.append((t, 0))
                if t.isLeaf():
                    break
                t = t.children[0]
            node.keys[i], t.keys[0] = t.keys[0], node.keys[i]
            node = t
            i = 0
        node.keys.pop(i)
        self.clearUnderflow(path)
        return True

    def clearUnderflow(self, path):
        while path:
            node, _ = path.pop()
            if not path:
                if not node.keys and node.children:
                    self.root = node.children[0]
                return
            if len(node.keys) >= self.minKeys:
                return
            parent, i = path[-1]
            if self.borrowFromSibling(parent, i):
                return
            self.merge(parent, i - 1 if i > 0 else i)

    def borrowFromSibling(self, parent, i):
        node = parent.children[i]
        if i > 0 and len(parent.children[i - 1].keys) > self.minKeys:
            left = parent.children[i - 1]
            node.keys.insert(0, parent.keys[i - 1])
            parent.keys[i - 1] = left.keys.pop()
            if left.children:
                node.children.insert(0, left.children.pop())
            return True
        if i + 1 < len(parent.children) and len(parent.children[i + 1].keys) > self.minKeys:
            right = parent.children[i + 1]
            node.keys.append(parent.keys[i])
            parent.keys[i] = right.keys.pop(0)
            if right.children:
                node.children.append(right.children.pop(0))
            return True
        return False

    def merge(self, parent, i):
        left, right = parent.children[i], parent.children[i + 1]
        left.keys += [parent.keys.pop(i)] + right.keys
        left.children += right.children
        parent.children.pop(i + 1)


def position(keys, x):
    i = 0
    while i < len(keys) and keys[i] < x:
        i += 1
    return i


def levels(t):
    rows, level = [], [t]
    while level:
        rows.append([list(node.keys) for node in level])
        level = [c for node in level for c in node.children]
    return rows


def inorder(t):
    if t.isLeaf():
        yield from t.keys
        return
    for i, key in enumerate(t.keys):
        yield from inorder(t.children[i])
        yield key
    yield from inorder(t.children[-1])


def height(t):
    h = 1
    while not t.isLeaf():
        t = t.children[0]
        h += 1
    return h


def fromLevels(rows, maxKeys=5):
    nodes = [[BTreeNode(keys) for keys in row] for row in rows]
    for upper, lower in zip(nodes, nodes[1:]):
        it = iter(lower)
        for node in upper:
            node.children = [next(it) for _ in range(len(node.keys) + 1)]
    tree = BTree(maxKeys)
    tree.root = nodes[0][0]
    return tree
