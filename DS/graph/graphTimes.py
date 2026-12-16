import random
import time

from graph import AdjacencyHash, AdjacencyList, AdjacencyMatrix, build
from graphTraversal import bfs

N = 2000
QUERIES = 10000
KINDS = {"matrix": AdjacencyMatrix, "list": AdjacencyList, "hash": AdjacencyHash}


def randomEdges(n, m, rng):
    edges = set()
    while len(edges) < m:
        u, v = rng.sample(range(n), 2)
        edges.add((min(u, v), max(u, v)))
    return sorted(edges)


def best(f, repeat=3):
    times = []
    for _ in range(repeat):
        t = time.perf_counter()
        f()
        times.append(time.perf_counter() - t)
    return min(times)


def stored(g):
    if isinstance(g, AdjacencyMatrix):
        return g.n * g.n
    return sum(len(a) for a in g.adj)


def measure(seed=2027):
    rng = random.Random(seed)
    queries = [tuple(rng.sample(range(N), 2)) for _ in range(QUERIES)]
    rows = []
    for label, m in [("sparse", 5 * N), ("dense", N * (N - 1) // 4)]:
        edges = randomEdges(N, m, rng)
        for name, kind in KINDS.items():
            g = build(kind, N, edges)
            row = {"graph": label, "edges": m, "kind": name, "stored": stored(g)}
            row["bfs"] = best(lambda: bfs(g, 0))
            row["hasEdge"] = best(lambda: [g.hasEdge(u, v) for u, v in queries]) / QUERIES * 1e6
            rows.append(row)
    return rows


if __name__ == "__main__":
    print(f"n = {N}, best of 3: bfs in ms, hasEdge in microseconds per query")
    for r in measure():
        print(f"{r['graph']:6s} m={r['edges']:7d} {r['kind']:6s} stored={r['stored']:8d} bfs={r['bfs'] * 1000:8.1f} hasEdge={r['hasEdge']:7.2f}")
