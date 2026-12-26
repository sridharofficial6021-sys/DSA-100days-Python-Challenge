"""
================================================================
 DAY 22 - BACKTRACKING (Part 2): GRIDS & CONSTRAINTS
================================================================
PATTERNS: DFS on a grid with "visited" marking, constraint pruning
SIGNAL WORDS -> "word in grid", "phone letters", "place N queens",
                "sudoku solver"
MEMORY TRICKS:
    * Grid DFS -> "MARK cell ('#'), explore 4 directions, RESTORE cell"
    * N-Queens -> "One queen per ROW. Track used cols, (r-c) and (r+c)
                   diagonals in 3 sets."
       same '\\' diagonal -> r - c is equal
       same '/'  diagonal -> r + c is equal
================================================================
"""


# ----------------------------------------------------------------
# PROBLEM 1 - Word Search  (LeetCode #79, Medium)
# ----------------------------------------------------------------
# Can `word` be built from adjacent (up/down/left/right) cells,
# using each cell at most once?
#   board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
#   "ABCCED" -> True, "SEE" -> True, "ABCB" -> False
#
# STEP BY STEP:
#   dfs(r, c, i):   # i = index of the letter we need now
#     i == len(word) -> True (all matched)
#     out of bounds or board[r][c] != word[i] -> False
#     tmp = board[r][c]; board[r][c] = '#'     (mark visited)
#     found = any dfs(neighbor, i+1)
#     board[r][c] = tmp                         (restore!)
#   Try dfs from every cell.
#
# TIME O(rows * cols * 4^L)   SPACE O(L)
# ----------------------------------------------------------------
def exist(board, word):
    rows, cols = len(board), len(board[0])

    def dfs(r, c, i):
        if i == len(word):
            return True
        if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] != word[i]:
            return False
        tmp, board[r][c] = board[r][c], "#"
        found = (dfs(r + 1, c, i + 1) or dfs(r - 1, c, i + 1) or
                 dfs(r, c + 1, i + 1) or dfs(r, c - 1, i + 1))
        board[r][c] = tmp
        return found

    return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))


# ----------------------------------------------------------------
# PROBLEM 2 - Letter Combinations of a Phone Number  (LeetCode #17)
# ----------------------------------------------------------------
#   "23" -> ["ad","ae","af","bd","be","bf","cd","ce","cf"]
#
# STEP BY STEP:
#   backtrack(i, path):
#     i == len(digits) -> record "".join(path)
#     for each letter of digits[i]: add, recurse i+1, remove
#
# TIME O(4^n * n)   SPACE O(n)
# ----------------------------------------------------------------
PHONE = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl",
         "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}


def letter_combinations(digits):
    if not digits:
        return []
    res = []

    def backtrack(i, path):
        if i == len(digits):
            res.append("".join(path))
            return
        for ch in PHONE[digits[i]]:
            path.append(ch)
            backtrack(i + 1, path)
            path.pop()

    backtrack(0, [])
    return res


# ----------------------------------------------------------------
# PROBLEM 3 - N-Queens  (LeetCode #51, Hard)
# ----------------------------------------------------------------
# Place n queens so none attack each other. Return all boards.
#   n = 4 -> [[".Q..","...Q","Q...","..Q."],
#             ["..Q.","Q...","...Q",".Q.."]]
#
# STEP BY STEP:
#   place(r):  (row by row - so rows never clash)
#     r == n -> record board
#     for c in range(n):
#        if c in cols or r-c in diag1 or r+c in diag2: skip
#        add to sets, put 'Q', place(r+1), remove from sets, put '.'
#
# TIME O(n!)   SPACE O(n^2) for the board
# ----------------------------------------------------------------
def solve_n_queens(n):
    res = []
    board = [["."] * n for _ in range(n)]
    cols, diag1, diag2 = set(), set(), set()

    def place(r):
        if r == n:
            res.append(["".join(row) for row in board])
            return
        for c in range(n):
            if c in cols or (r - c) in diag1 or (r + c) in diag2:
                continue
            cols.add(c); diag1.add(r - c); diag2.add(r + c)
            board[r][c] = "Q"
            place(r + 1)
            board[r][c] = "."
            cols.remove(c); diag1.remove(r - c); diag2.remove(r + c)

    place(0)
    return res


if __name__ == "__main__":
    b = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
    assert exist(b, "ABCCED") is True
    assert exist(b, "SEE") is True
    assert exist(b, "ABCB") is False

    assert letter_combinations("23") == ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
    assert letter_combinations("") == []

    assert solve_n_queens(4) == [[".Q..", "...Q", "Q...", "..Q."], ["..Q.", "Q...", "...Q", ".Q.."]]
    assert len(solve_n_queens(8)) == 92
    print("Day 22 - all tests passed")
