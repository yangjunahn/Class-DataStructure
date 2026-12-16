import itertools
import math
import random

from graph import AdjacencyHash, AdjacencyList, AdjacencyMatrix, build
from shortestPaths import bellmanFord, dijkstra, dijkstraArray, pathTo
from spanningTree import DisjointSet, bfsTree, dfsTree, kruskal, prim
from topologicalSort import topologicalSort, topologicalSortDfs

LETTERS = "abcdefg"
CAMPUS = [(0, 1, 4), (0, 2, 3), (1, 2, 5), (1, 3, 6), (2, 3, 7), (2, 4, 8), (3, 4, 2), (3, 5, 9), (4, 5, 1), (4, 6, 12), (5, 6, 10)]
COURSES = ["파이썬", "이산수학", "선형대수", "자료구조", "데이터베이스", "알고리즘", "머신러닝"]
PREREQ = [(0, 3), (1, 3), (0, 4), (3, 4), (3, 5), (1, 5), (2, 6), (5, 6)]
ROADS = [(0, 1, 7), (0, 2, 2), (2, 1, 3), (1, 3, 4), (2, 3, 8), (2, 4, 5), (4, 3, 1), (3, 5, 3), (4, 5, 7)]
NEGATIVE = [(0, 1, 2), (0, 2, 5), (2, 1, -4), (1, 3, 1)]
BELLMAN = [(0, 1, 4), (0, 2, 5), (1, 3, 3), (2, 1, -2), (2, 4, 4), (3, 4, -1), (4, 3, 2)]
NEGCYCLE = BELLMAN[:-1] + [(4, 3, -1)]
KINDS = [AdjacencyMatrix, AdjacencyList, AdjacencyHash]


def named(edges):
    return " ".join(f"{LETTERS[u]}{LETTERS[v]}({w})" for u, v, w in edges)


def spanningExample():
    g = build(AdjacencyHash, 7, CAMPUS)
    tree, total = prim(g, 0)
    print("prim from a:", named(tree), "total", total)
    tree, total = kruskal(g)
    print("kruskal:", named(tree), "total", total)
    print("dfs tree:", " ".join(LETTERS[u] + LETTERS[v] for u, v in dfsTree(g, 0)))
    print("bfs tree:", " ".join(LETTERS[u] + LETTERS[v] for u, v in bfsTree(g, 0)))


def topologicalExample():
    g = build(AdjacencyHash, 7, PREREQ, directed=True)
    print("in-degree order:", " → ".join(COURSES[u] for u in topologicalSort(g)))
    print("dfs order:", " → ".join(COURSES[u] for u in topologicalSortDfs(g)))
    g.addEdge(6, 3)
    print("with 머신러닝 → 자료구조:", topologicalSort(g), topologicalSortDfs(g))


def shortestExample():
    g = build(AdjacencyHash, 6, ROADS, directed=True)
    dist, parent = dijkstra(g, 0)
    print("dijkstra from a:", " ".join(f"{LETTERS[v]}{d}" for v, d in enumerate(dist)))
    print("path a->f:", " ".join(LETTERS[v] for v in pathTo(parent, 0, 5)))
    g = build(AdjacencyHash, 4, NEGATIVE, directed=True)
    print("negative edge, dijkstra:", dijkstra(g, 0)[0], "bellman-ford:", bellmanFord(g, 0)[0])
    g = build(AdjacencyHash, 5, BELLMAN, directed=True)
    print("bellman-ford from a:", " ".join(f"{LETTERS[v]}{d}" for v, d in enumerate(bellmanFord(g, 0)[0])))
    g = build(AdjacencyHash, 5, NEGCYCLE, directed=True)
    print("negative cycle d → e → d:", bellmanFord(g, 0))


def isSpanningTree(n, edges, tree):
    present = {(u, v) for u, v, _ in edges} | {(v, u) for u, v, _ in edges}
    sets = DisjointSet(n)
    return len(tree) == n - 1 and all((t[0], t[1]) in present and sets.union(t[0], t[1]) for t in tree)


def bruteForceMst(n, edges):
    return min(sum(w for _, _, w in tree) for tree in itertools.combinations(edges, n - 1) if isSpanningTree(n, edges, tree))


def floyd(n, edges):
    d = [[0 if u == v else math.inf for v in range(n)] for u in range(n)]
    for u, v, w in edges:
        d[u][v] = min(d[u][v], w)
    for k in range(n):
        for u in range(n):
            for v in range(n):
                d[u][v] = min(d[u][v], d[u][k] + d[k][v])
    return d


def randomConnected(n, rng, low, high):
    pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
    while True:
        edges = [(u, v, rng.randint(low, high)) for u, v in pairs if rng.random() < 0.5]
        sets = DisjointSet(n)
        for u, v, _ in edges:
            sets.union(u, v)
        if len({sets.find(v) for v in range(n)}) == 1:
            return edges


def randomChecks(rounds=200, seed=2027):
    rng = random.Random(seed)
    for _ in range(rounds):
        n = rng.randint(2, 6)
        edges = randomConnected(n, rng, 1, 9)
        best = bruteForceMst(n, edges)
        for kind in KINDS:
            g = build(kind, n, edges)
            for tree, total in [prim(g, rng.randrange(n)), kruskal(g)]:
                assert total == best and isSpanningTree(n, edges, tree)
            for tree in [dfsTree(g, 0), bfsTree(g, 0)]:
                assert isSpanningTree(n, edges, [(u, v, 0) for u, v in tree])

        n = rng.randint(1, 9)
        rank = rng.sample(range(n), n)
        dag = [(rank[i], rank[j]) for i in range(n) for j in range(i + 1, n) if rng.random() < 0.3]
        g = build(AdjacencyHash, n, dag, directed=True)
        for order in [topologicalSort(g), topologicalSortDfs(g)]:
            position = {v: i for i, v in enumerate(order)}
            assert len(order) == n and all(position[u] < position[v] for u, v in dag)
        if dag:
            u, v = rng.choice(dag)
            g.addEdge(v, u)
            assert topologicalSort(g) is None and topologicalSortDfs(g) is None

        n = rng.randint(1, 8)
        pairs = [(u, v) for u in range(n) for v in range(n) if u != v]
        edges = [(u, v, rng.randint(1, 9)) for u, v in pairs if rng.random() < 0.35]
        exact = floyd(n, edges)
        for kind in KINDS:
            g = build(kind, n, edges, directed=True)
            for s in range(n):
                assert dijkstra(g, s)[0] == dijkstraArray(g, s)[0] == bellmanFord(g, s)[0] == exact[s]
                dist, parent = dijkstra(g, s)
                for t in range(n):
                    if dist[t] < math.inf:
                        path = pathTo(parent, s, t)
                        assert sum(g.weight(x, y) for x, y in zip(path, path[1:])) == dist[t]

        edges = [(u, v, rng.randint(-4, 9)) for u, v in pairs if rng.random() < 0.3]
        exact = floyd(n, edges)
        g = build(AdjacencyHash, n, edges, directed=True)
        for s in range(n):
            negative = any(exact[s][v] < math.inf and exact[v][v] < 0 for v in range(n))
            result = bellmanFord(g, s)
            assert (result is None) == negative
            if result is not None:
                assert result[0] == exact[s]
    print(f"random checks: {rounds} rounds passed")


if __name__ == "__main__":
    spanningExample()
    topologicalExample()
    shortestExample()
    randomChecks()
