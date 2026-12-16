from collections import deque


def bfs(g, s, visited=None):
    if visited is None:
        visited = [False] * g.n
    visited[s] = True
    order = []
    queue = deque([s])
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in g.neighbors(u):
            if not visited[v]:
                visited[v] = True
                queue.append(v)
    return order


def dfs(g, s, visited=None):
    if visited is None:
        visited = [False] * g.n
    visited[s] = True
    order = [s]
    for v in g.neighbors(s):
        if not visited[v]:
            order += dfs(g, v, visited)
    return order


def dfsIterative(g, s, visited=None):
    if visited is None:
        visited = [False] * g.n
    visited[s] = True
    order = [s]
    stack = [(s, iter(g.neighbors(s)))]
    while stack:
        u, rest = stack[-1]
        v = next((x for x in rest if not visited[x]), None)
        if v is None:
            stack.pop()
        else:
            visited[v] = True
            order.append(v)
            stack.append((v, iter(g.neighbors(v))))
    return order


def components(g):
    visited = [False] * g.n
    label = [None] * g.n
    count = 0
    for s in range(g.n):
        if not visited[s]:
            for v in bfs(g, s, visited):
                label[v] = count
            count += 1
    return label


def distances(g, s):
    dist = [None] * g.n
    parent = [None] * g.n
    dist[s] = 0
    queue = deque([s])
    while queue:
        u = queue.popleft()
        for v in g.neighbors(u):
            if dist[v] is None:
                dist[v] = dist[u] + 1
                parent[v] = u
                queue.append(v)
    return dist, parent


def shortestPath(g, s, t):
    dist, parent = distances(g, s)
    if dist[t] is None:
        return None
    path = [t]
    while path[-1] != s:
        path.append(parent[path[-1]])
    return path[::-1]
