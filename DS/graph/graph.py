class AdjacencyMatrix:
    def __init__(self, n, directed=False, noEdge=0):
        self.n = n
        self.directed = directed
        self.noEdge = noEdge
        self.a = [[noEdge] * n for _ in range(n)]

    def addEdge(self, u, v, w=1):
        self.a[u][v] = w
        if not self.directed:
            self.a[v][u] = w

    def hasEdge(self, u, v):
        return self.a[u][v] != self.noEdge

    def weight(self, u, v):
        return self.a[u][v] if self.hasEdge(u, v) else None

    def neighbors(self, u):
        return [v for v in range(self.n) if self.a[u][v] != self.noEdge]


class AdjacencyList:
    def __init__(self, n, directed=False):
        self.n = n
        self.directed = directed
        self.adj = [[] for _ in range(n)]

    def addEdge(self, u, v, w=1):
        self.adj[u].append((v, w))
        if not self.directed and u != v:
            self.adj[v].append((u, w))

    def hasEdge(self, u, v):
        return any(x == v for x, _ in self.adj[u])

    def weight(self, u, v):
        for x, w in self.adj[u]:
            if x == v:
                return w
        return None

    def neighbors(self, u):
        return [v for v, _ in self.adj[u]]


class AdjacencyHash:
    def __init__(self, n, directed=False):
        self.n = n
        self.directed = directed
        self.adj = [{} for _ in range(n)]

    def addEdge(self, u, v, w=1):
        self.adj[u][v] = w
        if not self.directed:
            self.adj[v][u] = w

    def hasEdge(self, u, v):
        return v in self.adj[u]

    def weight(self, u, v):
        return self.adj[u].get(v)

    def neighbors(self, u):
        return list(self.adj[u])


def build(kind, n, edges, directed=False):
    g = kind(n, directed)
    for edge in edges:
        g.addEdge(*edge)
    return g


def degree(g, u):
    return len(g.neighbors(u))


def inDegree(g, v):
    return sum(1 for u in range(g.n) if g.hasEdge(u, v))


def edgesFrom(g, u):
    return [(v, g.weight(u, v)) for v in g.neighbors(u)]


def allEdges(g):
    return [(u, v, w) for u in range(g.n) for v, w in edgesFrom(g, u) if g.directed or u < v]
