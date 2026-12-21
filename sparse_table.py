# sparse table - answer range minimum queries fast
# build once, then each query just checks two overlapping blocks

import math


class SparseTable:
    def __init__(self, arr):
        self.arr = arr
        self.n = len(arr)
        self.logs = [0] * (self.n + 1)
        for i in range(2, self.n + 1):
            self.logs[i] = self.logs[i // 2] + 1

        # table[k][i] = minimum of the 2^k numbers starting at i
        self.table = [list(arr)]
        k = 1
        while (1 << k) <= self.n:
            prev = self.table[k - 1]
            step = 1 << (k - 1)
            row = []
            for i in range(self.n - (1 << k) + 1):
                row.append(min(prev[i], prev[i + step]))
            self.table.append(row)
            k += 1

    def query_min(self, left, right):
        # smallest value in arr[left..right], both ends included
        length = right - left + 1
        k = self.logs[length]
        block = 1 << k
        return min(self.table[k][left], self.table[k][right - block + 1])


nums = [4, 2, 7, 1, 9, 3, 8, 5]
st = SparseTable(nums)

print(st.query_min(0, 7))  # 1, smallest in the whole list
print(st.query_min(0, 2))  # 2
print(st.query_min(3, 5))  # 1
print(st.query_min(4, 7))  # 3
print(st.query_min(2, 2))  # 7, single element

small = SparseTable([10])
print(small.query_min(0, 0))  # 10
