# bucket sort - split numbers into buckets, sort each one, join them back

def bucket_sort(nums):
    if len(nums) <= 1:
        return nums

    # make one bucket for each tenth of the range
    low = min(nums)
    high = max(nums)
    size = high - low + 1
    bucket_count = len(nums)
    buckets = [[] for _ in range(bucket_count)]

    for num in nums:
        # work out which bucket this number belongs in
        index = int((num - low) / size * bucket_count)
        if index == bucket_count:
            index -= 1
        buckets[index].append(num)

    # sort each bucket with insertion sort and put them together
    result = []
    for bucket in buckets:
        for i in range(1, len(bucket)):
            key = bucket[i]
            j = i - 1
            while j >= 0 and bucket[j] > key:
                bucket[j + 1] = bucket[j]
                j -= 1
            bucket[j + 1] = key
        result.extend(bucket)

    return result


print(bucket_sort([0.42, 0.32, 0.33, 0.52, 0.37, 0.47, 0.51]))
print(bucket_sort([29, 25, 3, 49, 9, 37, 21, 43]))
print(bucket_sort([5, 2, 9, 1, 5, 6]))
print(bucket_sort([]))
print(bucket_sort([7]))
