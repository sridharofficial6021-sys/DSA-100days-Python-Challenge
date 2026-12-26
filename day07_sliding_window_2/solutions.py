"""
================================================================
 DAY 07 - SLIDING WINDOW (Part 2) + MONOTONIC DEQUE
================================================================
PATTERNS: Window with "need" counter, Fixed-size window, Deque
SIGNAL WORDS -> "minimum window containing", "permutation/anagram
                inside string", "max of every window of size k"
MEMORY TRICKS:
    * Min window -> "EXPAND until valid, then SHRINK while valid"
    * Fixed window of size k -> "add right, remove right-k"
    * Window max -> "deque keeps candidates in DECREASING order;
                     smaller ones behind a bigger new one are useless"
================================================================
"""
from collections import Counter, deque


# ----------------------------------------------------------------
# PROBLEM 1 - Minimum Window Substring  (LeetCode #76, Hard)
# ----------------------------------------------------------------
#   s = "ADOBECODEBANC", t = "ABC"  ->  "BANC"
#
# KEY INSIGHT:
#   need[ch]  = how many more of ch the window still needs
#   missing   = total chars still needed (len(t) at start)
#   Window is valid when missing == 0 -> try shrinking from left.
#
# STEP BY STEP:
#   1. need = Counter(t), missing = len(t)
#   2. For each right char:
#        if need[ch] > 0: missing -= 1      (it was useful)
#        need[ch] -= 1                      (may go negative = extra)
#   3. While missing == 0:
#        record window if smaller
#        give back s[left]: need[s[left]] += 1
#        if need[s[left]] > 0: missing += 1 (we lost a needed char)
#        left += 1
#
# TIME O(|s| + |t|)   SPACE O(charset)
# ----------------------------------------------------------------
def min_window(s, t):
    if not s or not t:
        return ""
    need = Counter(t)
    missing = len(t)
    left = 0
    best_len, best_l = float("inf"), 0
    for right, ch in enumerate(s):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1
        while missing == 0:
            if right - left + 1 < best_len:
                best_len, best_l = right - left + 1, left
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1
    return "" if best_len == float("inf") else s[best_l:best_l + best_len]


# ----------------------------------------------------------------
# PROBLEM 2 - Permutation in String  (LeetCode #567, Medium)
# ----------------------------------------------------------------
# Does s2 contain any permutation of s1?
#   s1 = "ab", s2 = "eidbaooo"  ->  True  ("ba")
#
# KEY INSIGHT: a permutation = same letter counts, same length.
# Slide a FIXED window of size len(s1) and compare counts.
#
# STEP BY STEP:
#   1. need = Counter(s1); window = Counter(first k chars)
#   2. Slide: add s2[i], remove s2[i-k] (delete key at zero)
#   3. If window == need at any point -> True
#
# TIME O(n * 26)   SPACE O(26)
# ----------------------------------------------------------------
def check_inclusion(s1, s2):
    k = len(s1)
    if k > len(s2):
        return False
    need = Counter(s1)
    window = Counter(s2[:k])
    if window == need:
        return True
    for i in range(k, len(s2)):
        window[s2[i]] += 1
        out = s2[i - k]
        window[out] -= 1
        if window[out] == 0:
            del window[out]
        if window == need:
            return True
    return False


# ----------------------------------------------------------------
# PROBLEM 3 - Sliding Window Maximum  (LeetCode #239, Hard)
# ----------------------------------------------------------------
#   nums = [1,3,-1,-3,5,3,6,7], k = 3  ->  [3,3,5,5,6,7]
#
# KEY INSIGHT (MONOTONIC DEQUE of INDICES, values decreasing):
#   - Before adding x, pop smaller values from the back:
#     they can NEVER be the max while x is in the window.
#   - Pop the front if it slid out of the window.
#   - Front of deque = current max.
#
# TIME O(n) (each index pushed/popped once)   SPACE O(k)
# ----------------------------------------------------------------
def max_sliding_window(nums, k):
    dq = deque()            # indices, nums[dq] decreasing
    res = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:  # front index left the window
            dq.popleft()
        if i >= k - 1:
            res.append(nums[dq[0]])
    return res


if __name__ == "__main__":
    assert min_window("ADOBECODEBANC", "ABC") == "BANC"
    assert min_window("a", "a") == "a"
    assert min_window("a", "aa") == ""

    assert check_inclusion("ab", "eidbaooo") is True
    assert check_inclusion("ab", "eidboaoo") is False

    assert max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert max_sliding_window([1], 1) == [1]
    print("Day 07 - all tests passed")
