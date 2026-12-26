"""
================================================================
 DAY 05 - TWO POINTERS (Part 2)
================================================================
PATTERNS: Opposite-end pointers (greedy move), Read/Write pointers
SIGNAL WORDS -> "max area", "trap water", "in place", "move to end"
MEMORY TRICKS:
    * Container / Trap water -> "Move the SHORTER wall.
                                The short wall is the bottleneck."
    * In-place filtering -> "Slow pointer WRITES, fast pointer READS"
================================================================
"""


# ----------------------------------------------------------------
# PROBLEM 1 - Container With Most Water  (LeetCode #11, Medium)
# ----------------------------------------------------------------
#   height = [1,8,6,2,5,4,8,3,7]  ->  49
# area = (r - l) * min(height[l], height[r])
#
# KEY INSIGHT: start with the widest container. Moving the TALLER
# wall can never help (width shrinks and the height is still capped
# by the short wall). So always move the SHORTER wall.
#
# STEP BY STEP:
#   1. l = 0, r = end, best = 0
#   2. best = max(best, area)
#   3. Move whichever side is shorter
#
# TIME O(n)   SPACE O(1)
# ----------------------------------------------------------------
def max_area(height):
    l, r = 0, len(height) - 1
    best = 0
    while l < r:
        best = max(best, (r - l) * min(height[l], height[r]))
        if height[l] < height[r]:
            l += 1
        else:
            r -= 1
    return best


# ----------------------------------------------------------------
# PROBLEM 2 - Trapping Rain Water  (LeetCode #42, Hard) *** FAMOUS ***
# ----------------------------------------------------------------
#   height = [0,1,0,2,1,0,1,3,2,1,2,1]  ->  6
#
# KEY INSIGHT: water above bar i = min(maxLeft, maxRight) - height[i]
#
# Approach A: two arrays left_max[] and right_max[] -> O(n) space
# Approach B: TWO POINTERS -> O(1) space
#   If left_max < right_max, the LEFT side is the bottleneck, so the
#   water at l is fully decided by left_max. Process l, move l.
#   Otherwise process r, move r.
#
# STEP BY STEP:
#   1. l, r = 0, end;  left_max = right_max = 0
#   2. If height[l] < height[r]:
#         left_max = max(left_max, height[l]); water += left_max - height[l]; l += 1
#      else: same on the right side; r -= 1
#
# TIME O(n)   SPACE O(1)
# ----------------------------------------------------------------
def trap(height):
    l, r = 0, len(height) - 1
    left_max = right_max = 0
    water = 0
    while l < r:
        if height[l] < height[r]:
            left_max = max(left_max, height[l])
            water += left_max - height[l]
            l += 1
        else:
            right_max = max(right_max, height[r])
            water += right_max - height[r]
            r -= 1
    return water


# ----------------------------------------------------------------
# PROBLEM 3 - Move Zeroes  (LeetCode #283, Easy)
# ----------------------------------------------------------------
# Move all 0s to the end in place, keep order of non-zeros.
#   [0, 1, 0, 3, 12]  ->  [1, 3, 12, 0, 0]
#
# KEY INSIGHT: "write" pointer marks where the next non-zero goes.
#
# STEP BY STEP:
#   1. write = 0
#   2. For read in range(n): if nums[read] != 0 ->
#         swap nums[write], nums[read]; write += 1
#
# Same trick solves: Remove Duplicates from Sorted Array (#26),
#                    Remove Element (#27)
# TIME O(n)   SPACE O(1)
# ----------------------------------------------------------------
def move_zeroes(nums):
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1
    return nums


if __name__ == "__main__":
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1

    assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert trap([4, 2, 0, 3, 2, 5]) == 9

    assert move_zeroes([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]
    assert move_zeroes([0]) == [0]
    print("Day 05 - all tests passed")
