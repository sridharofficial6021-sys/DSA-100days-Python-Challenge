"""
================================================================
 DAY 09 - MONOTONIC STACK
================================================================
PATTERN : Stack kept in sorted (increasing / decreasing) order
SIGNAL WORDS -> "next greater", "next smaller", "how many days
                until warmer", "largest rectangle", "span"
MEMORY TRICK:
    "Stack holds the people still WAITING for an answer.
     When a bigger element arrives, everyone smaller gets their
     answer and leaves (pop)."
TEMPLATE (next greater):
    stack = []            # indices waiting
    for i, x in enumerate(a):
        while stack and a[stack[-1]] < x:
            j = stack.pop(); answer[j] = x   # x is j's next greater
        stack.append(i)
================================================================
"""


# ----------------------------------------------------------------
# PROBLEM 1 - Daily Temperatures  (LeetCode #739, Medium)
# ----------------------------------------------------------------
#   [73,74,75,71,69,72,76,73]  ->  [1,1,4,2,1,1,0,0]
# answer[i] = days to wait for a warmer day (0 if never)
#
# STEP BY STEP:
#   1. stack of indices whose answer is unknown (temps decreasing)
#   2. For each day i: while today is warmer than stack top ->
#        j = pop, answer[j] = i - j
#   3. push i
#
# TIME O(n)   SPACE O(n)
# ----------------------------------------------------------------
def daily_temperatures(temps):
    answer = [0] * len(temps)
    stack = []
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            answer[j] = i - j
        stack.append(i)
    return answer


# ----------------------------------------------------------------
# PROBLEM 2 - Next Greater Element I  (LeetCode #496, Easy)
# ----------------------------------------------------------------
# nums1 is a subset of nums2. For each x in nums1, find the first
# greater number to its right IN nums2 (-1 if none).
#   nums1 = [4,1,2], nums2 = [1,3,4,2]  ->  [-1, 3, -1]
#
# STEP BY STEP:
#   1. Run the monotonic-stack template over nums2,
#      storing next_greater[value] = bigger value
#   2. Answer each nums1 value with next_greater.get(x, -1)
#
# TIME O(n + m)   SPACE O(n)
# ----------------------------------------------------------------
def next_greater_element(nums1, nums2):
    next_greater = {}
    stack = []
    for x in nums2:
        while stack and stack[-1] < x:
            next_greater[stack.pop()] = x
        stack.append(x)
    return [next_greater.get(x, -1) for x in nums1]


# ----------------------------------------------------------------
# PROBLEM 3 - Largest Rectangle in Histogram  (LeetCode #84, Hard)
# ----------------------------------------------------------------
#   heights = [2,1,5,6,2,3]  ->  10  (bars 5 and 6, width 2)
#
# KEY INSIGHT: keep an INCREASING stack of (start_index, height).
# When a shorter bar arrives, taller bars can't extend further
# right -> pop them and compute their area: height * (i - start).
# The new bar can extend LEFT to where the last popped bar started.
# Bars left in the stack at the end extend to the array end.
#
# DRY RUN [2,1,5,6,2,3]
#   i=1 h=1: pop (0,2) area 2*1=2,   push (0,1)
#   i=4 h=2: pop (3,6) area 6*1=6, pop (2,5) area 5*2=10, push (2,2)
#   end: (0,1) -> 1*6=6, (2,2) -> 2*4=8, (5,3) -> 3*1=3   best=10
#
# TIME O(n)   SPACE O(n)
# ----------------------------------------------------------------
def largest_rectangle_area(heights):
    stack = []          # (start_index, height), heights increasing
    best = 0
    for i, h in enumerate(heights):
        start = i
        while stack and stack[-1][1] > h:
            idx, height = stack.pop()
            best = max(best, height * (i - idx))
            start = idx                 # new bar extends back to here
        stack.append((start, h))
    n = len(heights)
    for idx, height in stack:
        best = max(best, height * (n - idx))
    return best


if __name__ == "__main__":
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 60, 90]) == [1, 1, 0]

    assert next_greater_element([4, 1, 2], [1, 3, 4, 2]) == [-1, 3, -1]
    assert next_greater_element([2, 4], [1, 2, 3, 4]) == [3, -1]

    assert largest_rectangle_area([2, 1, 5, 6, 2, 3]) == 10
    assert largest_rectangle_area([2, 4]) == 4
    print("Day 09 - all tests passed")
