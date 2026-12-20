# tarjan's algorithm - find strongly connected components in a directed graph
# a component is a group of nodes where every node can reach every other node

import sys
sys.setrecursionlimit(10000)


def strongly_connected_components(graph):
    # graph is a dict like {0: [1], 1: [2], 2: [0]}
    index_of = {}
    low = {}
    on_stack = set()
    stack = []
    components = []
    counter = [0]

    def visit(node):
        index_of[node] = counter[0]
        low[node] = counter[0]
        counter[0] += 1
        stack.append(node)
        on_stack.add(node)

        for nxt in graph.get(node, []):
            if nxt not in index_of:
                visit(nxt)
                low[node] = min(low[node], low[nxt])
            elif nxt in on_stack:
                # back edge to a node still on the stack
                low[node] = min(low[node], index_of[nxt])

        # node is the root of a component, pop it off the stack
        if low[node] == index_of[node]:
            comp = []
            while True:
                top = stack.pop()
                on_stack.remove(top)
                comp.append(top)
                if top == node:
                    break
            components.append(sorted(comp))

    for node in graph:
        if node not in index_of:
            visit(node)

    return components


graph = {
    0: [1],
    1: [2],
    2: [0, 3],
    3: [4],
    4: [5],
    5: [3],
    6: [],
}
print(strongly_connected_components(graph))
# [[3, 4, 5], [0, 1, 2], [6]] - order can vary, groups are what matter

# one big cycle, so everything is in a single component
cycle = {0: [1], 1: [2], 2: [3], 3: [0]}
print(strongly_connected_components(cycle))

# no cycles at all, every node is its own component
dag = {0: [1, 2], 1: [3], 2: [3], 3: []}
print(strongly_connected_components(dag))

print(strongly_connected_components({}))
print(strongly_connected_components({0: [0]}))  # self loop
