# graph coloring - give each vertex a color so that
# no two neighbours share the same color

def color_graph(graph):
    # graph is a dict: vertex -> list of neighbours
    colors = {}

    for vertex in graph:
        # collect colors already used by neighbours
        used = set()
        for neighbour in graph[vertex]:
            if neighbour in colors:
                used.add(colors[neighbour])

        # pick the smallest color nobody next to us has
        color = 0
        while color in used:
            color += 1
        colors[vertex] = color

    return colors


def is_valid(graph, colors):
    for vertex in graph:
        for neighbour in graph[vertex]:
            if colors[vertex] == colors[neighbour]:
                return False
    return True


# a small graph: a square with one diagonal
graph = {
    "a": ["b", "d", "c"],
    "b": ["a", "c"],
    "c": ["a", "b", "d"],
    "d": ["a", "c"],
}

result = color_graph(graph)
print(result)
print("valid:", is_valid(graph, result))
print("colors used:", len(set(result.values())))

# a triangle needs 3 colors
triangle = {
    1: [2, 3],
    2: [1, 3],
    3: [1, 2],
}

result = color_graph(triangle)
print(result)
print("valid:", is_valid(triangle, result))

# a line of 5 vertices needs only 2 colors
line = {
    0: [1],
    1: [0, 2],
    2: [1, 3],
    3: [2, 4],
    4: [3],
}

result = color_graph(line)
print(result)
print("valid:", is_valid(line, result))
print("colors used:", len(set(result.values())))
