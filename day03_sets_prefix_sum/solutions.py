"""
================================================================
 DAY 03 - SETS, PREFIX SUM, GRID HASHING
================================================================
PATTERNS: Hash Set "start of sequence", Prefix Sum + Hash Map
SIGNAL WORDS -> "longest consecutive", "subarray sum equals k",
                "count subarrays", "valid board"
MEMORY TRICKS:
    * Consecutive -> "Only START counting where x-1 is missing"
    * Subarray sum = k -> "prefix[j] - prefix[i] = k, so look up
                           (current_prefix - k) in a map"
    * Sudoku box id -> (row // 3, col // 3)
================================================================
"""
from collections import defaultdict


# ----------------------------------------------------------------
# PROBLEM 1 - Longest Consecutive Sequence  (LeetCode #128, Medium)
# ----------------------------------------------------------------
#   Input : [100, 4, 200, 1, 3, 2]   Output: 4   (1,2,3,4)
# Must run in O(n) -> sorting (n log n) is not allowed.
#
# KEY INSIGHT: put everything in a set. A number x is the START of
# a run only if x-1 is NOT in the set. Count upward only from starts,
# so each number is visited at most twice -> O(n).
#
# STEP BY STEP:
#   1. s = set(nums)
#   2. For each x in s: if x-1 not in s -> it's a start
#   3. length = 1; while x+length in s: length += 1
#   4. best = max(best, length)
#
# TIME O(n)   SPACE O(n)
# ----------------------------------------------------------------
def longest_consecutive(nums):
    s = set(nums)
    best = 0
    for x in s:
        if x - 1 not in s:              # x starts a sequence
            length = 1
            while x + length in s:
                length += 1
            best = max(best, length)
    return best


# ----------------------------------------------------------------
# PROBLEM 2 - Subarray Sum Equals K  (LeetCode #560, Medium)
# ----------------------------------------------------------------
# Count contiguous subarrays whose sum equals k (numbers can be < 0).
#   Input : nums = [1, 1, 1], k = 2    Output: 2
#
# WHY NOT SLIDING WINDOW? Negative numbers break the window logic.
#
# KEY INSIGHT (PREFIX SUM):
#   sum(i+1..j) = prefix[j] - prefix[i]
#   We want prefix[j] - prefix[i] = k  ->  prefix[i] = prefix[j] - k
#   So at each j, ask: "how many earlier prefixes equal (cur - k)?"
#
# STEP BY STEP:
#   1. seen = {0: 1}   (empty prefix, handles subarrays from index 0)
#   2. cur = 0, count = 0
#   3. For each x: cur += x; count += seen.get(cur - k, 0);
#                  seen[cur] += 1
#
# DRY RUN [1,1,1], k=2
#   x=1 cur=1 need -1 -> 0   seen {0:1,1:1}
#   x=1 cur=2 need  0 -> +1  seen {0:1,1:1,2:1}
#   x=1 cur=3 need  1 -> +1  count = 2
#
# TIME O(n)   SPACE O(n)
# ----------------------------------------------------------------
def subarray_sum(nums, k):
    seen = defaultdict(int)
    seen[0] = 1
    cur = count = 0
    for x in nums:
        cur += x
        count += seen[cur - k]
        seen[cur] += 1
    return count


# ----------------------------------------------------------------
# PROBLEM 3 - Valid Sudoku  (LeetCode #36, Medium)
# ----------------------------------------------------------------
# Check that no row, column, or 3x3 box repeats a digit ('.' = empty).
#
# KEY INSIGHT: keep a set per row, per column and per box.
#   box id = (r // 3, c // 3)  -> 9 boxes: (0,0) ... (2,2)
#
# STEP BY STEP:
#   1. rows, cols, boxes = dict of sets
#   2. For every filled cell v at (r, c):
#        if v already in rows[r] / cols[c] / boxes[(r//3, c//3)] -> False
#        else add it to all three
#   3. Return True
#
# TIME O(81) = O(1)   SPACE O(1)
# ----------------------------------------------------------------
def is_valid_sudoku(board):
    rows = defaultdict(set)
    cols = defaultdict(set)
    boxes = defaultdict(set)
    for r in range(9):
        for c in range(9):
            v = board[r][c]
            if v == ".":
                continue
            box = (r // 3, c // 3)
            if v in rows[r] or v in cols[c] or v in boxes[box]:
                return False
            rows[r].add(v)
            cols[c].add(v)
            boxes[box].add(v)
    return True


if __name__ == "__main__":
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert longest_consecutive([]) == 0

    assert subarray_sum([1, 1, 1], 2) == 2
    assert subarray_sum([1, 2, 3], 3) == 2
    assert subarray_sum([1, -1, 0], 0) == 3

    board = [
        ["5", "3", ".", ".", "7", ".", ".", ".", "."],
        ["6", ".", ".", "1", "9", "5", ".", ".", "."],
        [".", "9", "8", ".", ".", ".", ".", "6", "."],
        ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
        ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
        [".", "6", ".", ".", ".", ".", "2", "8", "."],
        [".", ".", ".", "4", "1", "9", ".", ".", "5"],
        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
    ]
    assert is_valid_sudoku(board) is True
    bad = [row[:] for row in board]
    bad[0][0] = "8"
    assert is_valid_sudoku(bad) is False
    print("Day 03 - all tests passed")
