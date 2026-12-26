"""
================================================================
 DAY 27 - DYNAMIC PROGRAMMING 1D (Part 1)
================================================================
PATTERN : Answer for n is built from answers for SMALLER n
SIGNAL WORDS -> "number of ways", "minimum/maximum cost",
                "can you reach", "fewest coins", choices at each step
MEMORY TRICK - the 4-step DP recipe:
    1. STATE      : what does dp[i] mean? (write it in words!)
    2. RECURRENCE : how does dp[i] use dp[i-1], dp[i-2], ...?
    3. BASE CASES : dp[0], dp[1]
    4. ORDER      : fill so every dp[i] needs only computed values
    "Recursion + memo (top-down) -> table (bottom-up) -> 2 variables"
================================================================
"""
from functools import lru_cache


# ----------------------------------------------------------------
# PROBLEM 1 - Climbing Stairs  (LeetCode #70, Easy)
# ----------------------------------------------------------------
# Climb 1 or 2 steps at a time. Ways to reach step n?
#   n=2 -> 2,  n=3 -> 3,  n=5 -> 8
#
#   STATE      : ways(i) = ways to reach step i
#   RECURRENCE : ways(i) = ways(i-1) + ways(i-2)   (last move was 1 or 2)
#   BASE       : ways(1) = 1, ways(2) = 2
#   -> it's Fibonacci! Only 2 variables needed.
#
# TIME O(n)   SPACE O(1)
# ----------------------------------------------------------------
def climb_stairs(n):
    if n <= 2:
        return n
    a, b = 1, 2                  # ways(i-2), ways(i-1)
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b


# ----------------------------------------------------------------
# PROBLEM 2 - House Robber  (LeetCode #198, Medium)
# ----------------------------------------------------------------
# Can't rob two ADJACENT houses. Max money?
#   [2,7,9,3,1]  ->  12   (2 + 9 + 1)
#
#   STATE      : dp[i] = best money from houses 0..i
#   RECURRENCE : dp[i] = max(dp[i-1],            skip house i
#                            dp[i-2] + nums[i])  rob house i
#   SPACE TRICK: keep only prev2, prev1
#
# Follow-up House Robber II (circle): answer =
#   max(rob(nums[1:]), rob(nums[:-1]))
# TIME O(n)   SPACE O(1)
# ----------------------------------------------------------------
def rob(nums):
    prev2 = prev1 = 0
    for x in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + x)
    return prev1


# ----------------------------------------------------------------
# PROBLEM 3 - Coin Change  (LeetCode #322, Medium) *** CLASSIC ***
# ----------------------------------------------------------------
# Fewest coins to make `amount` (unlimited coins). -1 if impossible.
#   coins = [1,2,5], amount = 11  ->  3  (5 + 5 + 1)
#
# WHY NOT GREEDY? coins [1,3,4], amount 6: greedy 4+1+1 = 3 coins,
# best is 3+3 = 2 coins.
#
#   STATE      : dp[a] = fewest coins to make amount a
#   RECURRENCE : dp[a] = min(dp[a - c] + 1) for every coin c <= a
#   BASE       : dp[0] = 0, everything else = infinity
#
# TOP-DOWN version shown too, so you see how memo -> table works.
# TIME O(amount * coins)   SPACE O(amount)
# ----------------------------------------------------------------
def coin_change(coins, amount):
    INF = float("inf")
    dp = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
    return dp[amount] if dp[amount] != INF else -1


def coin_change_memo(coins, amount):
    @lru_cache(maxsize=None)
    def best(a):
        if a == 0:
            return 0
        if a < 0:
            return float("inf")
        return min(best(a - c) + 1 for c in coins)

    ans = best(amount)
    return ans if ans != float("inf") else -1


if __name__ == "__main__":
    assert [climb_stairs(n) for n in (1, 2, 3, 5)] == [1, 2, 3, 8]

    assert rob([1, 2, 3, 1]) == 4
    assert rob([2, 7, 9, 3, 1]) == 12
    assert rob([]) == 0

    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0
    assert coin_change([1, 3, 4], 6) == 2
    assert coin_change_memo([1, 2, 5], 11) == 3
    print("Day 27 - all tests passed")
