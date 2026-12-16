import heapq
import math

from graph import edgesFrom


def dijkstra(g, s):
    dist = [math.inf] * g.n
    parent = [None] * g.n
    done = [False] * g.n
    dist[s] = 0
    heap = [(0, s)]
    while heap:
        d, u = heapq.heappop(heap)
        if done[u]:
            continue
        done[u] = True
        for v, w in edgesFrom(g, u):
            if not done[v] and d + w < dist[v]:
                dist[v] = d + w
                parent[v] = u
                heapq.heappush(heap, (dist[v], v))
    return dist, parent


def dijkstraArray(g, s):
    dist = [math.inf] * g.n
    parent = [None] * g.n
    done = [False] * g.n
    dist[s] = 0
    for _ in range(g.n):
        u = min((v for v in range(g.n) if not done[v]), key=lambda v: dist[v])
        if dist[u] == math.inf:
            break
        done[u] = True
        for v, w in edgesFrom(g, u):
            if not done[v] and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
    return dist, parent


def bellmanFord(g, s):
    edges = [(u, v, w) for u in range(g.n) for v, w in edgesFrom(g, u)]
    dist = [math.inf] * g.n
    parent = [None] * g.n
    dist[s] = 0
    for _ in range(g.n - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
                changed = True
        if not changed:
            break
    if any(dist[u] + w < dist[v] for u, v, w in edges):
        return None
    return dist, parent


def pathTo(parent, s, t):
    path = [t]
    while path[-1] != s:
        if parent[path[-1]] is None:
            return None
        path.append(parent[path[-1]])
    return path[::-1]
