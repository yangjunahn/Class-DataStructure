import random

from graph import AdjacencyHash, AdjacencyList, AdjacencyMatrix, build, degree, inDegree
from graphTraversal import bfs, components, dfs, dfsIterative, distances, shortestPath

FRIENDS = [(0, 1, 3), (0, 2, 1), (1, 3, 4), (2, 3, 2), (2, 4, 5), (3, 5, 1), (4, 5, 2)]
FOLLOWS = [(0, 1, 7), (1, 0, 4), (2, 0, 2), (1, 3, 5), (3, 2, 3), (2, 4, 6), (4, 2, 1), (5, 3, 8), (4, 5, 2)]
LETTERS = "abcdefghi"
MAZE = [(0, 1), (0, 4), (0, 6), (1, 2), (1, 4), (2, 3), (2, 5), (3, 7), (4, 5), (5, 8), (6, 8), (7, 8)]
ISLANDS = [(0, 3), (3, 5), (1, 4), (4, 7), (7, 1), (6, 2)]
KINDS = [AdjacencyMatrix, AdjacencyList, AdjacencyHash]


def representationExample():
    for directed, edges in [(False, FRIENDS), (True, FOLLOWS)]:
        graphs = [build(kind, 6, edges, directed) for kind in KINDS]
        print("directed" if directed else "undirected")
        for row in graphs[0].a:
            print("  ", row)
        print("   list:", [[(v, w) for v, w in graphs[1].adj[u]] for u in range(6)])
        for u in range(6):
            assert [sorted(g.neighbors(u)) for g in graphs[1:]] == [graphs[0].neighbors(u)] * 2
        if directed:
            print("   out:", [degree(graphs[1], u) for u in range(6)], "in:", [inDegree(graphs[0], u) for u in range(6)])
        else:
            print("   degree:", [degree(graphs[1], u) for u in range(6)], "edges:", len(edges))


def named(order):
    return " ".join(LETTERS[v] for v in order)


def traversalExample():
    g = build(AdjacencyList, 9, MAZE)
    print("bfs from a:", named(bfs(g, 0)))
    print("dfs from a:", named(dfs(g, 0)))
    print("dfs (stack):", named(dfsIterative(g, 0)))
    dist, _ = distances(g, 0)
    print("distance:", " ".join(f"{LETTERS[v]}{d}" for v, d in enumerate(dist)))
    print("path a->i:", named(shortestPath(g, 0, 8)))


def componentsExample():
    g = build(AdjacencyList, 8, ISLANDS)
    label = components(g)
    print("components:", label, "count", max(label) + 1)
    print("bfs from 0 only:", bfs(g, 0))


def deepPathExample(n=5000):
    g = build(AdjacencyList, n, [(i, i + 1) for i in range(n - 1)])
    try:
        dfs(g, 0)
        print("recursive dfs: ok")
    except RecursionError:
        print(f"recursive dfs on a path of {n}: RecursionError")
    print("stack dfs visits", len(dfsIterative(g, 0)))


def closure(g):
    reach = [[g.hasEdge(u, v) or u == v for v in range(g.n)] for u in range(g.n)]
    for k in range(g.n):
        for u in range(g.n):
            if reach[u][k]:
                for v in range(g.n):
                    reach[u][v] = reach[u][v] or reach[k][v]
    return reach


def randomChecks(rounds=200, seed=2027):
    rng = random.Random(seed)
    for _ in range(rounds):
        n = rng.randint(1, 12)
        directed = rng.random() < 0.5
        pairs = [(u, v) for u in range(n) for v in range(n) if u != v and (directed or u < v)]
        edges = [(u, v, rng.randint(1, 9)) for u, v in pairs if rng.random() < 0.25]
        graphs = [build(kind, n, edges, directed) for kind in KINDS]
        reach = closure(graphs[0])
        for u in range(n):
            for v in range(n):
                assert len({g.hasEdge(u, v) for g in graphs}) == 1
                assert len({g.weight(u, v) for g in graphs}) == 1
        for g in graphs:
            for s in range(n):
                reachable = {v for v in range(n) if reach[s][v]}
                b, d = bfs(g, s), dfs(g, s)
                assert d == dfsIterative(g, s)
                assert set(b) == set(d) == reachable and len(b) == len(d) == len(reachable)
                dist, _ = distances(g, s)
                assert [dist[v] for v in b] == sorted(dist[v] for v in b)
                for v in reachable:
                    path = shortestPath(g, s, v)
                    assert len(path) - 1 == dist[v] and all(g.hasEdge(x, y) for x, y in zip(path, path[1:]))
        if not directed:
            label = components(graphs[1])
            assert all((label[u] == label[v]) == reach[u][v] for u in range(n) for v in range(n))
    print(f"random checks: {rounds} graphs passed")


if __name__ == "__main__":
    representationExample()
    traversalExample()
    componentsExample()
    deepPathExample()
    randomChecks()
