"""
================================================================
 DAY 10 - BINARY SEARCH
================================================================
PATTERN : Halve the search space every step -> O(log n)
SIGNAL WORDS -> "sorted", "rotated sorted", "find in O(log n)",
                "minimum / first position"
MEMORY TRICK:
    "SORTED (even partly) + O(log n) = binary search.
     Ask each step: which HALF can I throw away?"
TEMPLATE (exact match):
    l, r = 0, n - 1
    while l <= r:
        m = (l + r) // 2
        if a[m] == target: return m
        if a[m] < target: l = m + 1
        else: r = m - 1
    return -1
================================================================
"""


# ----------------------------------------------------------------
# PROBLEM 1 - Binary Search  (LeetCode #704, Easy)
# ----------------------------------------------------------------
#   nums = [-1,0,3,5,9,12], target = 9  ->  4
# TIME O(log n)   SPACE O(1)
# ----------------------------------------------------------------
def binary_search(nums, target):
    l, r = 0, len(nums) - 1
    while l <= r:
        m = (l + r) // 2
        if nums[m] == target:
            return m
        if nums[m] < target:
            l = m + 1
        else:
            r = m - 1
    return -1


# ----------------------------------------------------------------
# PROBLEM 2 - Search in Rotated Sorted Array  (LeetCode #33, Medium)
# ----------------------------------------------------------------
#   nums = [4,5,6,7,0,1,2], target = 0  ->  4
#
# KEY INSIGHT: after rotation, at least ONE half around mid is
# always sorted. Check if target lies inside that sorted half;
# if yes go there, else go to the other half.
#
# STEP BY STEP:
#   1. If nums[m] == target -> m
#   2. If nums[l] <= nums[m]  (LEFT half sorted):
#         target in [nums[l], nums[m]) ? go left : go right
#   3. Else (RIGHT half sorted):
#         target in (nums[m], nums[r]] ? go right : go left
#
# TIME O(log n)   SPACE O(1)
# ----------------------------------------------------------------
def search_rotated(nums, target):
    l, r = 0, len(nums) - 1
    while l <= r:
        m = (l + r) // 2
        if nums[m] == target:
            return m
        if nums[l] <= nums[m]:                      # left half sorted
            if nums[l] <= target < nums[m]:
                r = m - 1
            else:
                l = m + 1
        else:                                       # right half sorted
            if nums[m] < target <= nums[r]:
                l = m + 1
            else:
                r = m - 1
    return -1


# ----------------------------------------------------------------
# PROBLEM 3 - Find Minimum in Rotated Sorted Array  (LeetCode #153)
# ----------------------------------------------------------------
#   [3,4,5,1,2] -> 1        [4,5,6,7,0,1,2] -> 0
#
# KEY INSIGHT: compare mid with the RIGHT end.
#   nums[m] > nums[r] -> the drop (minimum) is to the RIGHT of m
#   otherwise         -> minimum is at m or to its LEFT (keep m!)
#
# NOTE: loop is `while l < r` and `r = m` (not m - 1) because m
# itself could be the answer. Ends when l == r == min index.
# TIME O(log n)   SPACE O(1)
# ----------------------------------------------------------------
def find_min(nums):
    l, r = 0, len(nums) - 1
    while l < r:
        m = (l + r) // 2
        if nums[m] > nums[r]:
            l = m + 1
        else:
            r = m
    return nums[l]


if __name__ == "__main__":
    assert binary_search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert binary_search([-1, 0, 3, 5, 9, 12], 2) == -1

    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert search_rotated([1], 0) == -1
    assert search_rotated([3, 1], 1) == 1

    assert find_min([3, 4, 5, 1, 2]) == 1
    assert find_min([4, 5, 6, 7, 0, 1, 2]) == 0
    assert find_min([11, 13, 15, 17]) == 11
    print("Day 10 - all tests passed")
