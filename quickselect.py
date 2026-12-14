# quickselect - finds the k-th smallest number without sorting everything
# same partition idea as quick sort, but we only go into one side


def partition(nums, low, high):
    pivot = nums[high]
    i = low
    for j in range(low, high):
        if nums[j] <= pivot:
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
    nums[i], nums[high] = nums[high], nums[i]
    return i  # pivot is now at its correct sorted position


def kth_smallest(nums, k):
    # k starts from 1, so k=1 means the smallest number
    if k < 1 or k > len(nums):
        return None
    arr = nums[:]  # work on a copy so the original list stays as it is
    low = 0
    high = len(arr) - 1
    while low <= high:
        pos = partition(arr, low, high)
        if pos == k - 1:
            return arr[pos]
        elif pos < k - 1:
            low = pos + 1  # answer is on the right side
        else:
            high = pos - 1  # answer is on the left side


def kth_largest(nums, k):
    # k-th largest is just the (n - k + 1)-th smallest
    if k < 1 or k > len(nums):
        return None
    return kth_smallest(nums, len(nums) - k + 1)


nums = [7, 10, 4, 3, 20, 15]
print(nums)
print("1st smallest:", kth_smallest(nums, 1))
print("3rd smallest:", kth_smallest(nums, 3))
print("6th smallest:", kth_smallest(nums, 6))
print("2nd largest:", kth_largest(nums, 2))
print("original list unchanged:", nums)

print(kth_smallest([5, 5, 1, 9], 2))  # duplicates count separately
print(kth_smallest([42], 1))
print(kth_smallest([1, 2, 3], 5))  # k out of range
