"""
================================================================
 DAY 21 - BACKTRACKING (Part 1)
================================================================
PATTERN : Build choices one by one; undo (backtrack) after exploring
SIGNAL WORDS -> "all subsets", "all permutations", "all combinations",
                "generate every", "return ALL possible"
MEMORY TRICK:
    "CHOOSE -> EXPLORE -> UN-CHOOSE"
    path.append(x); backtrack(...); path.pop()
TEMPLATE:
    res = []
    def backtrack(start, path):
        if done(path):
            res.append(path[:])      # COPY! (path keeps changing)
            return
        for i in range(start, len(choices)):
            path.append(choices[i])  # choose
            backtrack(i + 1, path)   # explore  (i for reuse, i+1 for no reuse)
            path.pop()               # un-choose
================================================================
"""


# ----------------------------------------------------------------
# PROBLEM 1 - Subsets  (LeetCode #78, Medium)
# ----------------------------------------------------------------
#   [1,2,3] -> [[],[1],[1,2],[1,2,3],[1,3],[2],[2,3],[3]]
#
# KEY INSIGHT: EVERY node of the recursion tree is a valid subset,
# so record the path at every call (not only at leaves).
#
# STEP BY STEP:
#   backtrack(start, path):
#     record path
#     for i from start: add nums[i], recurse with i+1, remove
#
# TIME O(n * 2^n)   SPACE O(n) recursion
# ----------------------------------------------------------------
def subsets(nums):
    res = []

    def backtrack(start, path):
        res.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()

    backtrack(0, [])
    return res


# ----------------------------------------------------------------
# PROBLEM 2 - Permutations  (LeetCode #46, Medium)
# ----------------------------------------------------------------
#   [1,2,3] -> [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
#
# DIFFERENCE FROM SUBSETS: order matters and every number is used,
# so loop over ALL numbers each time and skip those already used.
#
# STEP BY STEP:
#   if len(path) == n -> record
#   for each x not used: mark used, add, recurse, remove, unmark
#
# TIME O(n * n!)   SPACE O(n)
# ----------------------------------------------------------------
def permutations(nums):
    res = []
    used = [False] * len(nums)

    def backtrack(path):
        if len(path) == len(nums):
            res.append(path[:])
            return
        for i, x in enumerate(nums):
            if used[i]:
                continue
            used[i] = True
            path.append(x)
            backtrack(path)
            path.pop()
            used[i] = False

    backtrack([])
    return res


# ----------------------------------------------------------------
# PROBLEM 3 - Combination Sum  (LeetCode #39, Medium)
# ----------------------------------------------------------------
# Distinct candidates; each may be used UNLIMITED times; sum = target.
#   [2,3,6,7], target 7 -> [[2,2,3],[7]]
#
# STEP BY STEP:
#   backtrack(start, path, remaining):
#     remaining == 0 -> record
#     for i from start:
#        if candidates[i] > remaining: break   (sorted -> prune)
#        add it, recurse with SAME i (reuse allowed), remove
#
# Using `start` (never going back) prevents duplicates like [3,2,2].
# TIME exponential   SPACE O(target / min)
# ----------------------------------------------------------------
def combination_sum(candidates, target):
    candidates.sort()
    res = []

    def backtrack(start, path, remaining):
        if remaining == 0:
            res.append(path[:])
            return
        for i in range(start, len(candidates)):
            c = candidates[i]
            if c > remaining:
                break
            path.append(c)
            backtrack(i, path, remaining - c)     # i, not i+1 -> reuse
            path.pop()

    backtrack(0, [], target)
    return res


if __name__ == "__main__":
    assert sorted(subsets([1, 2, 3])) == sorted([[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]])
    assert subsets([0]) == [[], [0]]

    assert len(permutations([1, 2, 3])) == 6
    assert sorted(permutations([0, 1])) == [[0, 1], [1, 0]]

    assert combination_sum([2, 3, 6, 7], 7) == [[2, 2, 3], [7]]
    assert combination_sum([2, 3, 5], 8) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
    assert combination_sum([2], 1) == []
    print("Day 21 - all tests passed")
