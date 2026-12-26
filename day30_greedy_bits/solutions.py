"""
================================================================
 DAY 30 - GREEDY + BIT MANIPULATION  (FINAL DAY!)
================================================================
PATTERNS: Kadane's algorithm, Greedy "farthest reach", XOR tricks
SIGNAL WORDS -> "maximum subarray", "can you reach the end",
                "appears once while others appear twice",
                "without extra space"
MEMORY TRICKS:
    * Kadane -> "If the running sum turns negative, DROP it and
                 start fresh - it can only hurt what comes next."
    * Jump Game -> "Track the FARTHEST index reachable. If you ever
                    stand beyond it, you're stuck."
    * XOR -> "x ^ x = 0, x ^ 0 = x, order doesn't matter:
              pairs cancel out, the single one survives."
BIT CHEAT SHEET:
    n & 1          -> is n odd?
    n & (n - 1)    -> removes the lowest set bit (count bits, power of 2)
    n & (n-1) == 0 -> power of two (n > 0)
    1 << k         -> 2^k;   (n >> k) & 1 -> k-th bit
    Missing number in [0..n] -> XOR all indices and all values
================================================================
"""


# ----------------------------------------------------------------
# PROBLEM 1 - Maximum Subarray  (LeetCode #53, Medium) *** MUST KNOW ***
# ----------------------------------------------------------------
#   [-2,1,-3,4,-1,2,1,-5,4]  ->  6   ([4,-1,2,1])
#
# STEP BY STEP (Kadane):
#   cur  = best sum of a subarray ENDING here
#   cur  = max(x, cur + x)      (start fresh OR extend)
#   best = max(best, cur)
#
# DRY RUN: x=-2 cur=-2 best=-2 | 1: cur=1 best=1 | -3: cur=-2
#          4: cur=4 best=4 | -1: 3 | 2: 5 best=5 | 1: 6 best=6 ...
# TIME O(n)   SPACE O(1)
# ----------------------------------------------------------------
def max_sub_array(nums):
    cur = best = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best


# ----------------------------------------------------------------
# PROBLEM 2 - Jump Game  (LeetCode #55, Medium)
# ----------------------------------------------------------------
# nums[i] = max jump length from i. Can you reach the last index?
#   [2,3,1,1,4] -> True       [3,2,1,0,4] -> False
#
# STEP BY STEP (Greedy):
#   reach = 0
#   for i, jump:
#     if i > reach -> False (can't even stand here)
#     reach = max(reach, i + jump)
#   return True
#
# (DP would be O(n^2); greedy is O(n) because only the farthest
#  reach matters.)
# TIME O(n)   SPACE O(1)
# ----------------------------------------------------------------
def can_jump(nums):
    reach = 0
    for i, jump in enumerate(nums):
        if i > reach:
            return False
        reach = max(reach, i + jump)
    return True


# ----------------------------------------------------------------
# PROBLEM 3 - Single Number  (LeetCode #136, Easy)
# ----------------------------------------------------------------
# Every element appears twice except one. O(n) time, O(1) space.
#   [4,1,2,1,2]  ->  4
#
# STEP BY STEP:
#   result = 0
#   for x: result ^= x
#   4^1^2^1^2 = 4 ^ (1^1) ^ (2^2) = 4 ^ 0 ^ 0 = 4
#
# TIME O(n)   SPACE O(1)
# ----------------------------------------------------------------
def single_number(nums):
    result = 0
    for x in nums:
        result ^= x
    return result


# BONUS (bit tricks you should be able to write in 30 seconds)
def count_bits(n):
    """Number of 1 bits (LeetCode #191) using n & (n - 1)."""
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


def missing_number(nums):
    """Numbers 0..n with one missing (LeetCode #268) via XOR."""
    result = len(nums)
    for i, x in enumerate(nums):
        result ^= i ^ x
    return result


if __name__ == "__main__":
    assert max_sub_array([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_sub_array([-1]) == -1
    assert max_sub_array([5, 4, -1, 7, 8]) == 23

    assert can_jump([2, 3, 1, 1, 4]) is True
    assert can_jump([3, 2, 1, 0, 4]) is False
    assert can_jump([0]) is True

    assert single_number([4, 1, 2, 1, 2]) == 4
    assert single_number([1]) == 1

    assert count_bits(11) == 3
    assert missing_number([3, 0, 1]) == 2
    assert missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    print("Day 30 - all tests passed. You finished the 30-day plan!")
