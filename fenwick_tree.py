# fenwick tree (binary indexed tree) - prefix sums and point
# updates in log n time, using much less memory than a segment tree


class FenwickTree:
    def __init__(self, nums):
        self.n = len(nums)
        self.tree = [0] * (self.n + 1)  # 1-based indexing inside
        for i, value in enumerate(nums):
            self.add(i, value)

    def add(self, index, delta):
        # add delta to the value at index (0-based outside)
        i = index + 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i  # move to the next range covering this index

    def prefix_sum(self, index):
        # sum of nums[0..index]
        total = 0
        i = index + 1
        while i > 0:
            total += self.tree[i]
            i -= i & -i
        return total

    def range_sum(self, left, right):
        if left == 0:
            return self.prefix_sum(right)
        return self.prefix_sum(right) - self.prefix_sum(left - 1)


nums = [3, 2, -1, 6, 5, 4, -3, 3]
ft = FenwickTree(nums)
print(ft.prefix_sum(4))      # 3 + 2 - 1 + 6 + 5 = 15
print(ft.range_sum(2, 5))    # -1 + 6 + 5 + 4 = 14
print(ft.range_sum(0, 7))    # whole list = 19

ft.add(2, 10)  # nums[2] goes from -1 to 9
print(ft.range_sum(2, 5))    # now 24
print(ft.prefix_sum(7))      # now 29

single = FenwickTree([7])
print(single.range_sum(0, 0))
single.add(0, -2)
print(single.prefix_sum(0))
