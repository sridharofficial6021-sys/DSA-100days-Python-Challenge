"""
================================================================
 DAY 02 - ARRAYS & HASHING (Part 2)
================================================================
PATTERNS: Hash map with a smart KEY, Bucket Sort, Prefix/Suffix
SIGNAL WORDS -> "group", "top k most frequent", "except self"
MEMORY TRICKS:
    * Group things?  -> "Same KEY = same group" (sorted word as key)
    * Top K frequent -> "Frequency is an index" (bucket sort)
    * Except self    -> "Left product x Right product"
================================================================
"""
from collections import defaultdict, Counter


# ----------------------------------------------------------------
# PROBLEM 1 - Group Anagrams  (LeetCode #49, Medium)
# ----------------------------------------------------------------
#   Input : ["eat","tea","tan","ate","nat","bat"]
#   Output: [["eat","tea","ate"], ["tan","nat"], ["bat"]]
#
# KEY INSIGHT: all anagrams look the SAME after sorting:
#   "eat" -> "aet", "tea" -> "aet", "ate" -> "aet"
# So use the sorted word as a dictionary key.
#
# STEP BY STEP:
#   1. groups = defaultdict(list)
#   2. For each word: key = "".join(sorted(word))
#   3. groups[key].append(word)
#   4. Return list(groups.values())
#
# FASTER KEY: a tuple of 26 letter counts -> O(n*k) not O(n*k log k)
# TIME O(n * k log k)   SPACE O(n * k)
# ----------------------------------------------------------------
def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        key = "".join(sorted(w))
        groups[key].append(w)
    return list(groups.values())


# ----------------------------------------------------------------
# PROBLEM 2 - Top K Frequent Elements  (LeetCode #347, Medium)
# ----------------------------------------------------------------
#   Input : nums = [1,1,1,2,2,3], k = 2   Output: [1, 2]
#
# OK SOLUTION : Counter + sort by count -> O(n log n)
# BEST        : BUCKET SORT -> O(n)
#   A number can appear at most n times, so make n+1 buckets where
#   bucket[c] = list of numbers that appear exactly c times.
#
# STEP BY STEP:
#   1. count = Counter(nums)            {1:3, 2:2, 3:1}
#   2. buckets[3]=[1], buckets[2]=[2], buckets[1]=[3]
#   3. Walk buckets from the END (highest freq) collecting k numbers
#
# TIME O(n)   SPACE O(n)
# ----------------------------------------------------------------
def top_k_frequent(nums, k):
    count = Counter(nums)
    buckets = [[] for _ in range(len(nums) + 1)]
    for num, c in count.items():
        buckets[c].append(num)

    result = []
    for c in range(len(buckets) - 1, 0, -1):     # high freq -> low freq
        for num in buckets[c]:
            result.append(num)
            if len(result) == k:
                return result
    return result


# ----------------------------------------------------------------
# PROBLEM 3 - Product of Array Except Self  (LeetCode #238, Medium)
# ----------------------------------------------------------------
# answer[i] = product of all nums except nums[i]. No division, O(n).
#   Input : [1, 2, 3, 4]   Output: [24, 12, 8, 6]
#
# KEY INSIGHT: answer[i] = (product of everything LEFT of i)
#                         x (product of everything RIGHT of i)
#
# STEP BY STEP:
#   1. Pass 1 (left -> right): answer[i] = running left product
#        [1, 1, 2, 6]
#   2. Pass 2 (right -> left): multiply by running right product
#        right: 1 -> 4 -> 12 -> 24
#        [1*24, 1*12, 2*4, 6*1] = [24, 12, 8, 6]
#
# TIME O(n)   SPACE O(1) extra (output array not counted)
# ----------------------------------------------------------------
def product_except_self(nums):
    n = len(nums)
    answer = [1] * n

    left = 1
    for i in range(n):
        answer[i] = left
        left *= nums[i]

    right = 1
    for i in range(n - 1, -1, -1):
        answer[i] *= right
        right *= nums[i]
    return answer


if __name__ == "__main__":
    out = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert sorted(sorted(g) for g in out) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]

    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert top_k_frequent([1], 1) == [1]

    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    print("Day 02 - all tests passed")
