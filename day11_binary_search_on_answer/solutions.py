"""
================================================================
 DAY 11 - BINARY SEARCH ON THE ANSWER
================================================================
PATTERN : Don't search the array - search the RANGE OF ANSWERS.
SIGNAL WORDS -> "minimum speed / capacity / time such that ...",
                "maximize the minimum", "within D days / H hours"
MEMORY TRICK:
    "If answer X works, every bigger X also works (monotonic).
     Binary search for the FIRST X that works."
TEMPLATE (find first True):
    lo, hi = smallest_possible, largest_possible
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(mid): hi = mid       # mid works -> try smaller
        else:             lo = mid + 1   # mid fails -> need bigger
    return lo
================================================================
"""


# ----------------------------------------------------------------
# PROBLEM 1 - Koko Eating Bananas  (LeetCode #875, Medium)
# ----------------------------------------------------------------
# piles of bananas, h hours. Each hour Koko eats up to k bananas
# from ONE pile. Smallest k that finishes in <= h hours?
#   piles = [3,6,7,11], h = 8  ->  4
#
# STEP BY STEP:
#   1. Answer range: k in [1, max(piles)]
#   2. feasible(k): hours = sum(ceil(p / k)) <= h
#      ceil without floats: (p + k - 1) // k
#   3. Binary search for the first feasible k
#
# TIME O(n log max)   SPACE O(1)
# ----------------------------------------------------------------
def min_eating_speed(piles, h):
    def feasible(k):
        return sum((p + k - 1) // k for p in piles) <= h

    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


# ----------------------------------------------------------------
# PROBLEM 2 - Capacity To Ship Packages Within D Days  (LeetCode #1011)
# ----------------------------------------------------------------
# Ship packages IN ORDER. Least ship capacity to finish in `days`?
#   weights = [1,2,3,4,5,6,7,8,9,10], days = 5  ->  15
#
# STEP BY STEP:
#   1. Range: lo = max(weights) (must carry the heaviest),
#             hi = sum(weights) (everything in one day)
#   2. feasible(cap): greedily fill each day; count days used
#   3. Binary search first feasible cap
#
# TIME O(n log sum)   SPACE O(1)
# ----------------------------------------------------------------
def ship_within_days(weights, days):
    def feasible(cap):
        used, load = 1, 0
        for w in weights:
            if load + w > cap:
                used += 1
                load = 0
            load += w
        return used <= days

    lo, hi = max(weights), sum(weights)
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


# ----------------------------------------------------------------
# PROBLEM 3 - Search a 2D Matrix  (LeetCode #74, Medium)
# ----------------------------------------------------------------
# Rows sorted, and each row starts after the previous row ends.
#   [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target 3 -> True
#
# KEY INSIGHT: it's really ONE sorted array of length rows*cols.
#   index m  ->  row = m // cols, col = m % cols
#
# TIME O(log(rows*cols))   SPACE O(1)
# ----------------------------------------------------------------
def search_matrix(matrix, target):
    rows, cols = len(matrix), len(matrix[0])
    l, r = 0, rows * cols - 1
    while l <= r:
        m = (l + r) // 2
        val = matrix[m // cols][m % cols]
        if val == target:
            return True
        if val < target:
            l = m + 1
        else:
            r = m - 1
    return False


if __name__ == "__main__":
    assert min_eating_speed([3, 6, 7, 11], 8) == 4
    assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30
    assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23

    assert ship_within_days([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
    assert ship_within_days([3, 2, 2, 4, 1, 4], 3) == 6

    m = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    assert search_matrix(m, 3) is True
    assert search_matrix(m, 13) is False
    print("Day 11 - all tests passed")
