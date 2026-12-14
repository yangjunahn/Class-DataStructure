graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 4, 5],
    3: [1],
    4: [1, 2, 6],
    5: [2, 6],
    6: [4, 5],
    7: [],
}


def dfs(graph, x, visited, order):
    visited.add(x)
    order.append(x)
    for y in graph[x]:
        if y not in visited:
            dfs(graph, y, visited, order)
    return order


if __name__ == "__main__":
    print(dfs(graph, 0, set(), []))
