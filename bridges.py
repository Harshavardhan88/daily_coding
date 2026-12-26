# bridges in an undirected graph - edges whose removal splits
# the graph into more pieces. dfs keeps for each node the earliest
# discovery time reachable from its subtree (low). an edge parent-child
# is a bridge when the child side cannot reach back above the parent,
# i.e. low[child] > disc[parent]

import sys
sys.setrecursionlimit(10000)


def find_bridges(n, edges):
    graph = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        graph[u].append((v, i))
        graph[v].append((u, i))

    disc = [-1] * n
    low = [0] * n
    timer = [0]
    result = []

    def dfs(u, parent_edge):
        disc[u] = low[u] = timer[0]
        timer[0] += 1
        for v, edge_id in graph[u]:
            if edge_id == parent_edge:
                continue
            if disc[v] == -1:
                dfs(v, edge_id)
                low[u] = min(low[u], low[v])
                if low[v] > disc[u]:
                    result.append((u, v))
            else:
                # back edge, pulls low down
                low[u] = min(low[u], disc[v])

    for start in range(n):
        if disc[start] == -1:
            dfs(start, -1)

    # sort each pair and the list so output is steady
    return sorted(tuple(sorted(e)) for e in result)


# two triangles joined by one edge, plus a tail
edges = [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5), (5, 3), (5, 6)]
print(find_bridges(7, edges))  # [(2, 3), (5, 6)]

print(find_bridges(4, [(0, 1), (1, 2), (2, 3)]))        # a line, every edge
print(find_bridges(4, [(0, 1), (1, 2), (2, 3), (3, 0)]))  # a cycle, none
print(find_bridges(3, [(0, 1), (0, 1), (1, 2)]))        # doubled edge is safe
print(find_bridges(5, [(0, 1), (3, 4)]))                # disconnected pieces
print(find_bridges(1, []))                              # single node
