# segment tree - answers range sum queries fast,
# and point updates stay fast too instead of rescanning the list

class SegmentTree:
    def __init__(self, nums):
        self.n = len(nums)
        self.tree = [0] * (4 * self.n)
        if self.n:
            self._build(nums, 0, 0, self.n - 1)

    def _build(self, nums, node, start, end):
        if start == end:
            self.tree[node] = nums[start]
            return
        mid = (start + end) // 2
        self._build(nums, node * 2 + 1, start, mid)
        self._build(nums, node * 2 + 2, mid + 1, end)
        self.tree[node] = self.tree[node * 2 + 1] + self.tree[node * 2 + 2]

    def update(self, index, value):
        self._update(0, 0, self.n - 1, index, value)

    def _update(self, node, start, end, index, value):
        if start == end:
            self.tree[node] = value
            return
        mid = (start + end) // 2
        if index <= mid:
            self._update(node * 2 + 1, start, mid, index, value)
        else:
            self._update(node * 2 + 2, mid + 1, end, index, value)
        self.tree[node] = self.tree[node * 2 + 1] + self.tree[node * 2 + 2]

    def range_sum(self, left, right):
        return self._query(0, 0, self.n - 1, left, right)

    def _query(self, node, start, end, left, right):
        # segment fully outside the asked range
        if right < start or end < left:
            return 0
        # segment fully inside, use its stored sum directly
        if left <= start and end <= right:
            return self.tree[node]
        mid = (start + end) // 2
        return (self._query(node * 2 + 1, start, mid, left, right)
                + self._query(node * 2 + 2, mid + 1, end, left, right))


nums = [1, 3, 5, 7, 9, 11]
tree = SegmentTree(nums)
print(tree.range_sum(0, 5))   # 36, whole list
print(tree.range_sum(1, 3))   # 3 + 5 + 7 = 15
print(tree.range_sum(2, 2))   # single element, 5

tree.update(2, 10)            # nums becomes [1, 3, 10, 7, 9, 11]
print(tree.range_sum(0, 5))   # 41
print(tree.range_sum(1, 3))   # 3 + 10 + 7 = 20

small = SegmentTree([4])
print(small.range_sum(0, 0))  # 4
small.update(0, -2)
print(small.range_sum(0, 0))  # -2
