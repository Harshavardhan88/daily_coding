# articulation points - vertices whose removal splits
# an undirected graph into more pieces
import sys
sys.setrecursionlimit(10000)


def articulation_points(n, edges):
    graph = [[] for _ in range(n)]
    for u, v in edges:
        if u == v:
            continue
        graph[u].append(v)
        graph[v].append(u)

    disc = [-1] * n   # time when a vertex was first visited
    low = [0] * n     # earliest disc reachable from its subtree
    parent = [-1] * n
    is_cut = [False] * n
    timer = [0]

    def dfs(u):
        disc[u] = low[u] = timer[0]
        timer[0] += 1
        children = 0
        for v in graph[u]:
            if disc[v] == -1:
                children += 1
                parent[v] = u
                dfs(v)
                low[u] = min(low[u], low[v])
                # v's side cannot reach above u without u,
                # so removing u disconnects it
                if parent[u] != -1 and low[v] >= disc[u]:
                    is_cut[u] = True
            elif v != parent[u]:
                # back edge to an ancestor already seen
                low[u] = min(low[u], disc[v])
        # root is a cut only if it has 2+ separate subtrees
        if parent[u] == -1 and children > 1:
            is_cut[u] = True

    for i in range(n):
        if disc[i] == -1:
            dfs(i)
    return [i for i in range(n) if is_cut[i]]


# two triangles joined at vertex 2, plus a tail 4-5
edges = [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 2), (4, 5)]
print(articulation_points(6, edges))  # [2, 4]

# a simple line - every middle vertex is a cut
print(articulation_points(4, [(0, 1), (1, 2), (2, 3)]))  # [1, 2]

# a cycle has no articulation point
print(articulation_points(4, [(0, 1), (1, 2), (2, 3), (3, 0)]))  # []

# disconnected graph: a line and a lone vertex
print(articulation_points(4, [(0, 1), (1, 2)]))  # [1]

print(articulation_points(1, []))  # []
print(articulation_points(2, [(0, 1)]))  # []
