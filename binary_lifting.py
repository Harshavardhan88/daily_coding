# binary lifting - jump up a tree in powers of two,
# so finding the lowest common ancestor stays fast

def build(n, edges, root=0):
    tree = [[] for _ in range(n)]
    for a, b in edges:
        tree[a].append(b)
        tree[b].append(a)

    log = max(1, n.bit_length())
    # up[k][v] = the node 2**k steps above v, -1 if there is none
    up = [[-1] * n for _ in range(log)]
    depth = [-1] * n
    depth[root] = 0

    stack = [root]
    order = [root]
    while stack:
        node = stack.pop()
        for nxt in tree[node]:
            if depth[nxt] == -1:
                depth[nxt] = depth[node] + 1
                up[0][nxt] = node
                stack.append(nxt)
                order.append(nxt)

    for k in range(1, log):
        for node in range(n):
            mid = up[k - 1][node]
            if mid != -1:
                up[k][node] = up[k - 1][mid]

    return up, depth


def kth_ancestor(up, node, k):
    bit = 0
    while k > 0 and node != -1:
        if bit >= len(up):
            return -1  # jumping further than the tree is tall
        if k & 1:
            node = up[bit][node]
        k >>= 1
        bit += 1
    return node


def lca(up, depth, a, b):
    # bring both nodes to the same depth first
    if depth[a] < depth[b]:
        a, b = b, a
    a = kth_ancestor(up, a, depth[a] - depth[b])
    if a == b:
        return a

    # jump both up together, staying just below the answer
    for k in range(len(up) - 1, -1, -1):
        if up[k][a] != up[k][b]:
            a = up[k][a]
            b = up[k][b]
    return up[0][a]


edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6), (4, 7)]
up, depth = build(8, edges)

print(depth)                      # depth of each node
print(lca(up, depth, 7, 3))       # 1
print(lca(up, depth, 7, 5))       # 0
print(lca(up, depth, 5, 6))       # 2
print(lca(up, depth, 4, 7))       # 4, a node is its own ancestor here
print(kth_ancestor(up, 7, 2))     # 1
print(kth_ancestor(up, 7, 3))     # 0, the root
print(kth_ancestor(up, 7, 4))     # -1, went past the root

# a straight line tree
up2, depth2 = build(5, [(0, 1), (1, 2), (2, 3), (3, 4)])
print(lca(up2, depth2, 4, 2))     # 2
print(kth_ancestor(up2, 4, 0))    # 4, zero steps up
