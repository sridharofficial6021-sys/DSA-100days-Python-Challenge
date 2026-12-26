"""
================================================================
 DAY 28 - DYNAMIC PROGRAMMING 1D (Part 2) + 0/1 KNAPSACK
================================================================
PATTERNS: LIS, "Can the prefix be split?", 0/1 Knapsack (subset sum)
SIGNAL WORDS -> "longest increasing", "can be segmented into words",
                "split into two equal-sum parts", "pick or skip each item"
MEMORY TRICKS:
    * LIS O(n log n) -> "tails[i] = smallest ending of an increasing
                         run of length i+1. bisect to replace."
    * Word Break -> "dp[i] = s[:i] can be built. Look back for a
                     word that ENDS at i and starts at a True spot."
    * 0/1 Knapsack -> "Loop the capacity BACKWARDS so each item is
                       used at most once."
================================================================
"""
from bisect import bisect_left


# ----------------------------------------------------------------
# PROBLEM 1 - Longest Increasing Subsequence  (LeetCode #300, Medium)
# ----------------------------------------------------------------
#   [10,9,2,5,3,7,101,18]  ->  4   (2,3,7,101)
#
# APPROACH A - O(n^2) DP (explain this first in interviews):
#   STATE      : dp[i] = length of LIS ENDING at index i
#   RECURRENCE : dp[i] = 1 + max(dp[j]) for j < i with nums[j] < nums[i]
#   ANSWER     : max(dp)
#
# APPROACH B - O(n log n) "patience sorting":
#   tails = []
#   for x: pos = bisect_left(tails, x)
#          if pos == len(tails): tails.append(x)   (extends longest)
#          else: tails[pos] = x                     (better, smaller end)
#   answer = len(tails)   (tails is NOT the actual subsequence!)
# ----------------------------------------------------------------
def length_of_lis_n2(nums):
    if not nums:
        return 0
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


def length_of_lis(nums):
    tails = []
    for x in nums:
        pos = bisect_left(tails, x)
        if pos == len(tails):
            tails.append(x)
        else:
            tails[pos] = x
    return len(tails)


# ----------------------------------------------------------------
# PROBLEM 2 - Word Break  (LeetCode #139, Medium)
# ----------------------------------------------------------------
#   "leetcode", ["leet","code"]  ->  True
#   "catsandog", ["cats","dog","sand","and","cat"] -> False
#
#   STATE      : dp[i] = True if s[:i] can be segmented
#   BASE       : dp[0] = True (empty string)
#   RECURRENCE : dp[i] = True if some j < i has dp[j] True
#                and s[j:i] is a dictionary word
#   SPEED-UP   : only check lengths up to the longest word
#
# TIME O(n * maxLen)   SPACE O(n)
# ----------------------------------------------------------------
def word_break(s, word_dict):
    words = set(word_dict)
    max_len = max(map(len, words), default=0)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    for i in range(1, len(s) + 1):
        for j in range(max(0, i - max_len), i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    return dp[len(s)]


# ----------------------------------------------------------------
# PROBLEM 3 - Partition Equal Subset Sum  (LeetCode #416, Medium)
# ----------------------------------------------------------------
#   [1,5,11,5]  ->  True   ([1,5,5] and [11])
#   [1,2,3,5]   ->  False
#
# KEY INSIGHT: total must be even, then we need a subset summing to
# total // 2 -> classic 0/1 KNAPSACK (each number picked at most once).
#
#   STATE      : dp[s] = True if some subset sums to s
#   BASE       : dp[0] = True
#   FOR each x : for s from target DOWN to x: dp[s] |= dp[s - x]
#   (Going DOWN means dp[s - x] is still from BEFORE using x.)
#
# TIME O(n * target)   SPACE O(target)
# ----------------------------------------------------------------
def can_partition(nums):
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True
    for x in nums:
        for s in range(target, x - 1, -1):
            dp[s] = dp[s] or dp[s - x]
    return dp[target]


if __name__ == "__main__":
    for f in (length_of_lis, length_of_lis_n2):
        assert f([10, 9, 2, 5, 3, 7, 101, 18]) == 4
        assert f([0, 1, 0, 3, 2, 3]) == 4
        assert f([7, 7, 7, 7]) == 1

    assert word_break("leetcode", ["leet", "code"]) is True
    assert word_break("applepenapple", ["apple", "pen"]) is True
    assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False

    assert can_partition([1, 5, 11, 5]) is True
    assert can_partition([1, 2, 3, 5]) is False
    print("Day 28 - all tests passed")
