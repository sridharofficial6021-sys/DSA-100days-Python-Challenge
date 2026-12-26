"""
================================================================
 DAY 06 - SLIDING WINDOW (Part 1)
================================================================
PATTERN : Variable-size window [left .. right]
SIGNAL WORDS -> "longest / shortest SUBSTRING or SUBARRAY",
                "contiguous", "at most k", "without repeating"
MEMORY TRICK:
    "RIGHT grows the window, LEFT shrinks it when it becomes invalid."
TEMPLATE:
    left = 0
    for right in range(len(s)):
        add s[right] to window
        while window is INVALID:
            remove s[left]; left += 1
        best = max(best, right - left + 1)
================================================================
"""


# ----------------------------------------------------------------
# PROBLEM 1 - Best Time to Buy and Sell Stock  (LeetCode #121, Easy)
# ----------------------------------------------------------------
#   prices = [7,1,5,3,6,4]  ->  5   (buy at 1, sell at 6)
#
# KEY INSIGHT: walk the days, remember the CHEAPEST price so far.
# Profit if sold today = price - cheapest.
#
# TIME O(n)   SPACE O(1)
# ----------------------------------------------------------------
def max_profit(prices):
    cheapest = float("inf")
    best = 0
    for p in prices:
        cheapest = min(cheapest, p)
        best = max(best, p - cheapest)
    return best


# ----------------------------------------------------------------
# PROBLEM 2 - Longest Substring Without Repeating Characters
#             (LeetCode #3, Medium)  *** TOP-10 INTERVIEW QUESTION ***
# ----------------------------------------------------------------
#   "abcabcbb" -> 3 ("abc")     "bbbbb" -> 1     "pwwkew" -> 3 ("wke")
#
# KEY INSIGHT: remember the LAST index of each char. When a repeat
# shows up inside the window, jump left past its previous position.
#
# STEP BY STEP:
#   1. last = {}, left = 0
#   2. For right, ch:
#        if ch in last and last[ch] >= left: left = last[ch] + 1
#        last[ch] = right
#        best = max(best, right - left + 1)
#
# DRY RUN "abba"
#   r=0 a left=0 best=1 | r=1 b best=2 | r=2 b seen at 1 -> left=2
#   r=3 a seen at 0 but 0 < left so ignore -> window "ba" best=2
#
# TIME O(n)   SPACE O(charset)
# ----------------------------------------------------------------
def length_of_longest_substring(s):
    last = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1
        last[ch] = right
        best = max(best, right - left + 1)
    return best


# ----------------------------------------------------------------
# PROBLEM 3 - Longest Repeating Character Replacement
#             (LeetCode #424, Medium)
# ----------------------------------------------------------------
# You may replace at most k chars. Longest substring of ONE letter?
#   s = "AABABBA", k = 1  ->  4
#
# KEY INSIGHT: a window is valid if
#     window_length - count_of_most_frequent_char <= k
# (the others are the ones we must replace)
#
# STEP BY STEP:
#   1. count = {}, max_freq = 0, left = 0
#   2. Add s[right]; update max_freq
#   3. If (right - left + 1) - max_freq > k: shrink once from left
#   4. best = max(best, window length)
#
# TRICK: max_freq never needs to go down - a smaller max_freq can
# never produce a longer answer than one we already recorded.
#
# TIME O(n)   SPACE O(26)
# ----------------------------------------------------------------
def character_replacement(s, k):
    count = {}
    left = max_freq = best = 0
    for right, ch in enumerate(s):
        count[ch] = count.get(ch, 0) + 1
        max_freq = max(max_freq, count[ch])
        while (right - left + 1) - max_freq > k:
            count[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0

    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    assert length_of_longest_substring("pwwkew") == 3
    assert length_of_longest_substring("abba") == 2
    assert length_of_longest_substring("") == 0

    assert character_replacement("ABAB", 2) == 4
    assert character_replacement("AABABBA", 1) == 4
    print("Day 06 - all tests passed")
