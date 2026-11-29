# floyd warshall - shortest path between every pair of nodes
# works with negative edges too, as long as there is no negative cycle

INF = float("inf")


def floyd_warshall(graph):
    # graph is a 2d list, graph[i][j] is the edge weight or INF if no edge
    n = len(graph)
    dist = [row[:] for row in graph]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


def has_negative_cycle(dist):
    # if any node can reach itself with negative cost, there is a cycle
    for i in range(len(dist)):
        if dist[i][i] < 0:
            return True
    return False


def show(dist):
    for row in dist:
        print(["inf" if x == INF else x for x in row])


graph = [
    [0, 3, INF, 7],
    [8, 0, 2, INF],
    [5, INF, 0, 1],
    [2, INF, INF, 0],
]

result = floyd_warshall(graph)
print("shortest distances between all pairs:")
show(result)
print("has negative cycle:", has_negative_cycle(result))

# a graph with a negative edge, but no negative cycle
graph2 = [
    [0, 1, INF],
    [INF, 0, -2],
    [INF, INF, 0],
]

result2 = floyd_warshall(graph2)
print("\nwith a negative edge:")
show(result2)
print("has negative cycle:", has_negative_cycle(result2))
