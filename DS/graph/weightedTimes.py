import random
import time

from graph import AdjacencyHash, build
from shortestPaths import bellmanFord, dijkstra, dijkstraArray
from spanningTree import kruskal, prim

N = 2000


def randomEdges(n, m, rng):
    edges = {}
    while len(edges) < m:
        u, v = rng.sample(range(n), 2)
        edges[(min(u, v), max(u, v))] = rng.randint(1, 100)
    return [(u, v, w) for (u, v), w in sorted(edges.items())]


def best(f, repeat=3):
    times = []
    for _ in range(repeat):
        t = time.perf_counter()
        f()
        times.append(time.perf_counter() - t)
    return min(times)


def measure(seed=2027):
    rng = random.Random(seed)
    rows = []
    for label, m in [("sparse", 5 * N), ("dense", N * (N - 1) // 4)]:
        g = build(AdjacencyHash, N, randomEdges(N, m, rng))
        for name, run in [("prim", lambda: prim(g, 0)), ("kruskal", lambda: kruskal(g)),
                          ("dijkstra", lambda: dijkstra(g, 0)), ("dijkstraArray", lambda: dijkstraArray(g, 0)),
                          ("bellmanFord", lambda: bellmanFord(g, 0))]:
            rows.append({"graph": label, "edges": m, "algorithm": name, "seconds": best(run)})
        assert prim(g, 0)[1] == kruskal(g)[1]
        assert dijkstra(g, 0)[0] == dijkstraArray(g, 0)[0] == bellmanFord(g, 0)[0]
    return rows


if __name__ == "__main__":
    print(f"n = {N}, best of 3, milliseconds")
    for r in measure():
        print(f"{r['graph']:6s} m={r['edges']:7d} {r['algorithm']:13s} {r['seconds'] * 1000:9.1f}")
