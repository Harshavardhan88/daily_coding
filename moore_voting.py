# moore's voting algorithm - find the majority element
# the element that appears more than half the time, if there is one
# idea: pair up different elements and cancel them out,
# whatever is left standing at the end is the only possible majority

def majority_element(nums):
    candidate = None
    count = 0

    for num in nums:
        if count == 0:
            candidate = num
            count = 1
        elif num == candidate:
            count += 1
        else:
            count -= 1

    # candidate is only a guess, check it really is more than half
    if nums.count(candidate) > len(nums) // 2:
        return candidate
    return None


def elements_over_fraction(nums, k):
    # same idea, but find every element appearing more than n/k times
    # there can be at most k-1 of them, so keep k-1 candidates
    candidates = {}

    for num in nums:
        if num in candidates:
            candidates[num] += 1
        elif len(candidates) < k - 1:
            candidates[num] = 1
        else:
            # one vote against everybody
            for key in list(candidates):
                candidates[key] -= 1
                if candidates[key] == 0:
                    del candidates[key]

    result = []
    for key in candidates:
        if nums.count(key) > len(nums) // k:
            result.append(key)
    return sorted(result)


print(majority_element([3, 2, 3]))               # 3
print(majority_element([2, 2, 1, 1, 1, 2, 2]))   # 2
print(majority_element([1, 2, 3]))               # None, nobody has half
print(majority_element([7]))                     # 7
print(majority_element([]))                      # None

print(elements_over_fraction([1, 1, 1, 3, 3, 2, 2, 2], 3))  # [1, 2]
print(elements_over_fraction([5, 5, 5, 5, 1, 2, 3], 2))     # [5]
