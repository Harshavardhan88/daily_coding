# eulerian path - a walk that uses every edge exactly once
# works only when 0 or 2 vertices have odd degree, and all
# edges sit in one connected piece (ignoring isolated vertices)

def eulerian_path(n, edges):
    graph = [[] for _ in range(n)]
    degree = [0] * n
    for i, (u, v) in enumerate(edges):
        graph[u].append((v, i))
        graph[v].append((u, i))
        degree[u] += 1
        degree[v] += 1

    if not edges:
        return []

    odd = [v for v in range(n) if degree[v] % 2 == 1]
    if len(odd) not in (0, 2):
        return []

    # start at an odd vertex if there is one, else any with an edge
    start = odd[0] if odd else edges[0][0]

    # hierholzer's idea: keep walking unused edges, and when stuck,
    # that vertex belongs at the end of the path
    used = [False] * len(edges)
    stack = [start]
    path = []

    while stack:
        v = stack[-1]
        # drop neighbours whose edge is already used
        while graph[v] and used[graph[v][-1][1]]:
            graph[v].pop()
        if graph[v]:
            to, edge_id = graph[v].pop()
            if not used[edge_id]:
                used[edge_id] = True
                stack.append(to)
        else:
            path.append(stack.pop())

    path.reverse()

    # if some edge was never reached, the graph was disconnected
    if len(path) != len(edges) + 1:
        return []
    return path


# a square with one diagonal: vertices 0 and 2 are odd
print(eulerian_path(4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]))

# a triangle is a circuit, so it starts and ends at the same place
print(eulerian_path(3, [(0, 1), (1, 2), (2, 0)]))

# a simple line
print(eulerian_path(3, [(0, 1), (1, 2)]))

# four odd vertices, so no eulerian path exists
print(eulerian_path(4, [(0, 1), (0, 2), (0, 3)]))

# two separate triangles cannot be covered in one walk
print(eulerian_path(6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)]))

print(eulerian_path(3, []))
