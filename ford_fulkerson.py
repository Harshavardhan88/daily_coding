# ford-fulkerson - max flow from a source to a sink
# keep pushing flow along any path that still has room,
# using reverse edges so a bad earlier choice can be undone
from collections import deque


def max_flow(n, edges, source, sink):
    # cap[u][v] = room left on edge u -> v
    cap = [[0] * n for _ in range(n)]
    for u, v, c in edges:
        cap[u][v] += c

    total = 0
    while True:
        # bfs to find a path from source to sink with room left
        parent = [-1] * n
        parent[source] = source
        q = deque([source])
        while q and parent[sink] == -1:
            u = q.popleft()
            for v in range(n):
                if parent[v] == -1 and cap[u][v] > 0:
                    parent[v] = u
                    q.append(v)

        if parent[sink] == -1:
            break  # no path left, flow is max

        # the tightest edge on the path limits how much we can push
        push = float("inf")
        v = sink
        while v != source:
            push = min(push, cap[parent[v]][v])
            v = parent[v]

        v = sink
        while v != source:
            u = parent[v]
            cap[u][v] -= push
            cap[v][u] += push  # reverse edge, lets flow be cancelled later
            v = u
        total += push

    return total


# small network: 0 -> 1 (10), 0 -> 2 (10), 1 -> 3 (10), 2 -> 3 (10), 1 -> 2 (5)
edges = [(0, 1, 10), (0, 2, 10), (1, 3, 10), (2, 3, 10), (1, 2, 5)]
print(max_flow(4, edges, 0, 3))  # 20

# one narrow edge in the middle limits everything
edges = [(0, 1, 100), (1, 2, 3), (2, 3, 100)]
print(max_flow(4, edges, 0, 3))  # 3

# no path at all
print(max_flow(3, [(0, 1, 5)], 0, 2))  # 0

# classic textbook example, answer is 23
edges = [(0, 1, 16), (0, 2, 13), (1, 2, 10), (2, 1, 4), (1, 3, 12),
         (2, 4, 14), (3, 2, 9), (4, 3, 7), (3, 5, 20), (4, 5, 4)]
print(max_flow(6, edges, 0, 5))  # 23
