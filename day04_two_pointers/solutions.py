"""
================================================================
 DAY 04 - TWO POINTERS (Part 1)
================================================================
PATTERN : Two pointers moving TOWARD each other (left, right)
SIGNAL WORDS -> "sorted array", "palindrome", "pair/triplet with
                sum", "reverse in place"
MEMORY TRICK:
    "SORTED + PAIR = two pointers.
     Sum too small -> move LEFT up. Sum too big -> move RIGHT down."
TEMPLATE:
    l, r = 0, len(a) - 1
    while l < r:
        if condition: ...; l += 1; r -= 1
        elif too_small: l += 1
        else: r -= 1
================================================================
"""


# ----------------------------------------------------------------
# PROBLEM 1 - Valid Palindrome  (LeetCode #125, Easy)
# ----------------------------------------------------------------
# Ignore non-alphanumeric chars and case.
#   "A man, a plan, a canal: Panama" -> True
#   "race a car"                     -> False
#
# STEP BY STEP:
#   1. l = 0, r = end
#   2. Skip characters that are not letters/digits on both sides
#   3. Compare lowercase chars; mismatch -> False
#   4. Move inward; if they cross -> True
#
# TIME O(n)   SPACE O(1)
# ----------------------------------------------------------------
def is_palindrome(s):
    l, r = 0, len(s) - 1
    while l < r:
        while l < r and not s[l].isalnum():
            l += 1
        while l < r and not s[r].isalnum():
            r -= 1
        if s[l].lower() != s[r].lower():
            return False
        l += 1
        r -= 1
    return True


# ----------------------------------------------------------------
# PROBLEM 2 - Two Sum II, Sorted Input  (LeetCode #167, Medium)
# ----------------------------------------------------------------
# Array is SORTED. Return 1-based indices. O(1) extra space.
#   numbers = [2, 7, 11, 15], target = 9  ->  [1, 2]
#
# KEY INSIGHT: sorted means
#   sum too small -> only moving l RIGHT can increase it
#   sum too big   -> only moving r LEFT can decrease it
#
# TIME O(n)   SPACE O(1)
# ----------------------------------------------------------------
def two_sum_sorted(numbers, target):
    l, r = 0, len(numbers) - 1
    while l < r:
        s = numbers[l] + numbers[r]
        if s == target:
            return [l + 1, r + 1]
        if s < target:
            l += 1
        else:
            r -= 1
    return []


# ----------------------------------------------------------------
# PROBLEM 3 - 3Sum  (LeetCode #15, Medium)  *** VERY COMMON ***
# ----------------------------------------------------------------
# All UNIQUE triplets that sum to 0.
#   [-1, 0, 1, 2, -1, -4]  ->  [[-1,-1,2], [-1,0,1]]
#
# KEY INSIGHT: "3Sum = fix one number + Two Sum II on the rest"
#
# STEP BY STEP:
#   1. SORT the array
#   2. For each i: skip if nums[i] == nums[i-1] (duplicate anchor)
#      (early stop: if nums[i] > 0 no triplet can sum to 0)
#   3. Two pointers l = i+1, r = end looking for -nums[i]
#   4. On a match: save it, move both, skip duplicates of l
#
# TIME O(n^2)   SPACE O(1) besides output (sorting aside)
# ----------------------------------------------------------------
def three_sum(nums):
    nums.sort()
    res = []
    n = len(nums)
    for i in range(n - 2):
        if nums[i] > 0:
            break
        if i > 0 and nums[i] == nums[i - 1]:
            continue                            # skip duplicate anchors
        l, r = i + 1, n - 1
        while l < r:
            s = nums[i] + nums[l] + nums[r]
            if s < 0:
                l += 1
            elif s > 0:
                r -= 1
            else:
                res.append([nums[i], nums[l], nums[r]])
                l += 1
                r -= 1
                while l < r and nums[l] == nums[l - 1]:
                    l += 1                      # skip duplicate seconds
    return res


if __name__ == "__main__":
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("race a car") is False
    assert is_palindrome(" ") is True

    assert two_sum_sorted([2, 7, 11, 15], 9) == [1, 2]
    assert two_sum_sorted([2, 3, 4], 6) == [1, 3]

    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum([0, 0, 0, 0]) == [[0, 0, 0]]
    assert three_sum([0, 1, 1]) == []
    print("Day 04 - all tests passed")
