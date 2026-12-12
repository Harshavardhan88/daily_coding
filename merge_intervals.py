# merge intervals - combine overlapping ranges into one
# sort by start time first, then walk through and merge
# anything that overlaps with the previous interval

def merge_intervals(intervals):
    if not intervals:
        return []

    # sort by start so overlaps sit next to each other
    intervals = sorted(intervals, key=lambda x: x[0])
    merged = [list(intervals[0])]

    for start, end in intervals[1:]:
        last = merged[-1]
        if start <= last[1]:
            # overlapping, just stretch the end if needed
            last[1] = max(last[1], end)
        else:
            merged.append([start, end])

    return merged


def total_covered(intervals):
    # how much time the merged intervals cover in total
    total = 0
    for start, end in merge_intervals(intervals):
        total += end - start
    return total


meetings = [[1, 3], [2, 6], [8, 10], [15, 18]]
print(merge_intervals(meetings))  # [[1, 6], [8, 10], [15, 18]]

# unsorted input should still work
print(merge_intervals([[5, 7], [1, 4], [2, 3], [9, 12]]))  # [[1, 4], [5, 7], [9, 12]]

# touching intervals count as overlapping
print(merge_intervals([[1, 4], [4, 5]]))  # [[1, 5]]

# one interval fully inside another
print(merge_intervals([[1, 10], [2, 3], [4, 5]]))  # [[1, 10]]

print(merge_intervals([]))  # []
print(merge_intervals([[3, 5]]))  # [[3, 5]]

print(total_covered(meetings))  # 5 + 2 + 3 = 10
