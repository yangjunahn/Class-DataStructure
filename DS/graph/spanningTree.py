import heapq
from collections import deque

from graph import allEdges, edgesFrom


def dfsTree(g, s, visited=None, tree=None):
    if visited is None:
        visited, tree = [False] * g.n, []
    visited[s] = True
    for v in g.neighbors(s):
        if not visited[v]:
            tree.append((s, v))
            dfsTree(g, v, visited, tree)
    return tree


def bfsTree(g, s):
    visited = [False] * g.n
    visited[s] = True
    tree = []
    queue = deque([s])
    while queue:
        w = queue.popleft()
        for u in g.neighbors(w):
            if not visited[u]:
                visited[u] = True
                tree.append((w, u))
                queue.append(u)
    return tree


def prim(g, s=0):
    inTree = [False] * g.n
    tree = []
    total = 0
    heap = [(0, s, None)]
    while heap:
        w, u, x = heapq.heappop(heap)
        if inTree[u]:
            continue
        inTree[u] = True
        if x is not None:
            tree.append((x, u, w))
            total += w
        for v, wv in edgesFrom(g, u):
            if not inTree[v]:
                heapq.heappush(heap, (wv, v, u))
    return tree, total


class DisjointSet:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
        return True


def kruskal(g):
    sets = DisjointSet(g.n)
    tree = []
    total = 0
    for u, v, w in sorted(allEdges(g), key=lambda e: e[2]):
        if sets.union(u, v):
            tree.append((u, v, w))
            total += w
            if len(tree) == g.n - 1:
                break
    return tree, total
