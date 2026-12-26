"""
================================================================
 DAY 01 - ARRAYS & HASHING (Part 1)
================================================================
PATTERN : Hash Map / Hash Set
SIGNAL WORDS -> "pair that sums to", "seen before", "duplicate",
                "count", "frequency", "anagram"
MEMORY TRICK:
    "Store what you've SEEN, look up what you NEED."
    A dict/set turns an O(n) search into an O(1) lookup.

HOW TO PRACTICE: read the problem only, close this file, solve it
yourself in my_solutions/, then compare. Run: python solutions.py
================================================================
"""
from collections import Counter


# ----------------------------------------------------------------
# PROBLEM 1 - Two Sum  (LeetCode #1, Easy)
# ----------------------------------------------------------------
# Given nums and target, return indices of the two numbers that
# add up to target. Exactly one answer exists.
#   Input : nums = [2, 7, 11, 15], target = 9
#   Output: [0, 1]          (2 + 7 = 9)
#
# BRUTE FORCE: try every pair (i, j) -> O(n^2)
#
# KEY INSIGHT: for each number x the partner we NEED is target - x.
#              If we already SAW it, we are done.
#
# STEP BY STEP:
#   1. seen = {}   (value -> index)
#   2. For each x at index i: need = target - x
#   3. If need in seen -> return [seen[need], i]
#   4. Else store seen[x] = i
#
# DRY RUN nums=[2,7,11,15], target=9
#   i=0 x=2 need=7  seen={}     -> store {2:0}
#   i=1 x=7 need=2  2 in seen!  -> return [0, 1]
#
# TIME O(n)   SPACE O(n)
# ----------------------------------------------------------------
def two_sum(nums, target):
    seen = {}                       # value -> index
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:            # partner already seen
            return [seen[need], i]
        seen[x] = i                 # store AFTER checking (never pair x with itself)
    return []


# ----------------------------------------------------------------
# PROBLEM 2 - Contains Duplicate  (LeetCode #217, Easy)
# ----------------------------------------------------------------
# Return True if any value appears at least twice.
#   Input : [1, 2, 3, 1]  -> True
#   Input : [1, 2, 3, 4]  -> False
#
# KEY INSIGHT: a set remembers what we have seen in O(1).
#
# STEP BY STEP:
#   1. seen = set()
#   2. For each x: if x in seen -> True, else add it
#   3. Loop ends -> False
#
# ONE-LINER: return len(set(nums)) != len(nums)
# TIME O(n)   SPACE O(n)
# ----------------------------------------------------------------
def contains_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False


# ----------------------------------------------------------------
# PROBLEM 3 - Valid Anagram  (LeetCode #242, Easy)
# ----------------------------------------------------------------
# Is t a rearrangement of the letters of s?
#   "anagram", "nagaram" -> True
#   "rat", "car"         -> False
#
# KEY INSIGHT: anagrams have IDENTICAL letter counts.
#
# STEP BY STEP:
#   1. If lengths differ -> False
#   2. count[ch] += 1 for s, count[ch] -= 1 for t
#   3. Every count must be 0
#
# TIME O(n)   SPACE O(1)  (at most 26 letters)
# ----------------------------------------------------------------

#write with valid one
def is_anagram(s, t):
    if len(s) != len(t):
        return False
    count = {}
    for a, b in zip(s, t):
        count[a] = count.get(a, 0) + 1
        count[b] = count.get(b, 0) - 1
    return all(v == 0 for v in count.values())
    # Pythonic: return Counter(s) == Counter(t)


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]

    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False

    assert is_anagram("anagram", "nagaram") is True
    assert is_anagram("rat", "car") is False
    assert Counter("listen") == Counter("silent")
    print("Day 01 - all tests passed")
