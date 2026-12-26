"""
================================================================
 DAY 29 - DYNAMIC PROGRAMMING 2D (GRIDS & TWO STRINGS)
================================================================
PATTERN : dp[i][j] built from its top / left / diagonal neighbors
SIGNAL WORDS -> "paths in a grid", "two strings", "common
                subsequence", "minimum edits / operations"
MEMORY TRICKS:
    * Grid paths -> "ways(cell) = ways(above) + ways(left)"
    * Two strings -> "dp[i][j] = answer for s1[:i] and s2[:j].
       Chars MATCH -> go DIAGONAL. Don't match -> best of the options."
    * Draw the table on paper with an extra row/col for empty strings!
================================================================
"""


# ----------------------------------------------------------------
# PROBLEM 1 - Unique Paths  (LeetCode #62, Medium)
# ----------------------------------------------------------------
# m x n grid, move only RIGHT or DOWN. Paths from top-left to
# bottom-right?   m=3, n=7 -> 28
#
#   STATE      : dp[r][c] = number of ways to reach (r, c)
#   BASE       : first row and first column = 1 (only one way)
#   RECURRENCE : dp[r][c] = dp[r-1][c] + dp[r][c-1]
#   SPACE TRICK: one row is enough: row[c] += row[c-1]
#
# TIME O(m*n)   SPACE O(n)
# ----------------------------------------------------------------
def unique_paths(m, n):
    row = [1] * n
    for _ in range(1, m):
        for c in range(1, n):
            row[c] += row[c - 1]        # above (old row[c]) + left
    return row[-1]


# ----------------------------------------------------------------
# PROBLEM 2 - Longest Common Subsequence  (LeetCode #1143, Medium)
# ----------------------------------------------------------------
#   "abcde", "ace"  ->  3   ("ace")
#
#   STATE      : dp[i][j] = LCS of a[:i] and b[:j]
#   BASE       : row 0 and col 0 = 0 (an empty string)
#   RECURRENCE :
#     a[i-1] == b[j-1] -> dp[i][j] = 1 + dp[i-1][j-1]       (diagonal)
#     else             -> dp[i][j] = max(dp[i-1][j], dp[i][j-1])
#
#        ""  a  c  e
#   ""    0  0  0  0
#   a     0  1  1  1
#   b     0  1  1  1
#   c     0  1  2  2
#   d     0  1  2  2
#   e     0  1  2  3   <- answer
#
# TIME O(n*m)   SPACE O(n*m)
# ----------------------------------------------------------------
def longest_common_subsequence(a, b):
    n, m = len(a), len(b)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[n][m]


# ----------------------------------------------------------------
# PROBLEM 3 - Edit Distance  (LeetCode #72, Medium) *** FAMOUS ***
# ----------------------------------------------------------------
# Min insert / delete / replace operations to turn a into b.
#   "horse" -> "ros"  =  3
#
#   STATE : dp[i][j] = min ops to turn a[:i] into b[:j]
#   BASE  : dp[i][0] = i (delete all), dp[0][j] = j (insert all)
#   RECURRENCE:
#     a[i-1] == b[j-1] -> dp[i-1][j-1]              (free, no op)
#     else 1 + min( dp[i-1][j],     # DELETE a's char
#                   dp[i][j-1],     # INSERT b's char
#                   dp[i-1][j-1] )  # REPLACE
#
# TIME O(n*m)   SPACE O(n*m)
# ----------------------------------------------------------------
def min_distance(a, b):
    n, m = len(a), len(b)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        dp[i][0] = i
    for j in range(m + 1):
        dp[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    return dp[n][m]


if __name__ == "__main__":
    assert unique_paths(3, 7) == 28
    assert unique_paths(3, 2) == 3
    assert unique_paths(1, 1) == 1

    assert longest_common_subsequence("abcde", "ace") == 3
    assert longest_common_subsequence("abc", "abc") == 3
    assert longest_common_subsequence("abc", "def") == 0

    assert min_distance("horse", "ros") == 3
    assert min_distance("intention", "execution") == 5
    assert min_distance("", "abc") == 3
    print("Day 29 - all tests passed")
