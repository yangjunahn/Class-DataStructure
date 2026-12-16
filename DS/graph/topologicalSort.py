from collections import deque


def topologicalSort(g):
    inDegree = [0] * g.n
    for u in range(g.n):
        for v in g.neighbors(u):
            inDegree[v] += 1
    queue = deque(u for u in range(g.n) if inDegree[u] == 0)
    order = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in g.neighbors(u):
            inDegree[v] -= 1
            if inDegree[v] == 0:
                queue.append(v)
    return order if len(order) == g.n else None


def topologicalSortDfs(g):
    state = [0] * g.n
    finished = []

    def visit(u):
        state[u] = 1
        for v in g.neighbors(u):
            if state[v] == 1:
                return False
            if state[v] == 0 and not visit(v):
                return False
        state[u] = 2
        finished.append(u)
        return True

    for u in range(g.n):
        if state[u] == 0 and not visit(u):
            return None
    return finished[::-1]
