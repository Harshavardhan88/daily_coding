# union find - keeps track of which items are in the same group
# also called disjoint set union, handy for connectivity problems

class UnionFind:
    def __init__(self, size):
        # every item starts in its own group
        self.parent = list(range(size))
        # size of each group, used to keep the tree flat
        self.group_size = [1] * size
        self.groups = size

    def find(self, x):
        # follow parents up to the group leader,
        # and shortcut the path on the way back
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        # merge the groups of a and b, returns True if they were separate
        root_a = self.find(a)
        root_b = self.find(b)
        if root_a == root_b:
            return False
        # attach the smaller group under the bigger one
        if self.group_size[root_a] < self.group_size[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        self.group_size[root_a] += self.group_size[root_b]
        self.groups -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)

    def size_of(self, x):
        return self.group_size[self.find(x)]


# 5 friends, connect some of them
uf = UnionFind(5)
print(uf.connected(0, 1))  # False, nobody connected yet

uf.union(0, 1)
uf.union(1, 2)
print(uf.connected(0, 2))  # True, 0-1-2 are one group
print(uf.connected(0, 3))  # False
print(uf.groups)           # 3 groups left: {0,1,2}, {3}, {4}

print(uf.union(0, 2))      # False, already in the same group
uf.union(3, 4)
print(uf.connected(3, 4))  # True
print(uf.size_of(0))       # 3
print(uf.groups)           # 2 groups left
