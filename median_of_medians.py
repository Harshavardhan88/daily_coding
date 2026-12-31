# median of medians - find the k-th smallest number in guaranteed linear time
# quickselect can be slow if the pivot is bad every time.
# this picks a good pivot by taking medians of groups of 5.


def median_of_medians(numbers, k):
    # k is 0-based, so k=0 means the smallest
    if not numbers or k < 0 or k >= len(numbers):
        return None

    if len(numbers) <= 5:
        return sorted(numbers)[k]

    # split into groups of 5 and take the median of each group
    medians = []
    for i in range(0, len(numbers), 5):
        group = sorted(numbers[i:i + 5])
        medians.append(group[len(group) // 2])

    # the median of those medians is our pivot
    pivot = median_of_medians(medians, len(medians) // 2)

    smaller = [x for x in numbers if x < pivot]
    equal = [x for x in numbers if x == pivot]
    bigger = [x for x in numbers if x > pivot]

    if k < len(smaller):
        return median_of_medians(smaller, k)
    if k < len(smaller) + len(equal):
        return pivot
    return median_of_medians(bigger, k - len(smaller) - len(equal))


def median(numbers):
    if not numbers:
        return None
    return median_of_medians(numbers, len(numbers) // 2)


if __name__ == "__main__":
    nums = [7, 10, 4, 3, 20, 15]
    print("numbers:", nums)
    print("smallest:", median_of_medians(nums, 0))
    print("3rd smallest:", median_of_medians(nums, 2))
    print("largest:", median_of_medians(nums, len(nums) - 1))
    print("median:", median(nums))

    big = [12, 3, 5, 7, 19, 26, 1, 8, 15, 4, 11, 9]
    print("median of", big, "is", median(big))
