"""
================================================================
 DAY 24 - GRAPHS: DFS & BFS ON GRIDS AND ADJACENCY LISTS
================================================================
PATTERNS: Flood fill (DFS), Graph copy with a hash map, Multi-source BFS
SIGNAL WORDS -> "islands", "connected", "regions", "clone graph",
                "minimum minutes / steps to spread"
MEMORY TRICKS:
    * "A GRID IS A GRAPH: each cell has 4 neighbors"
    * "DFS = go deep (count / mark regions).
       BFS = go wide in layers (SHORTEST steps / time)."
    * Multi-source BFS -> "Put ALL starting points in the queue at once"
DIRECTIONS: for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
================================================================
"""
from collections import deque


# ----------------------------------------------------------------
# PROBLEM 1 - Number of Islands  (LeetCode #200, Medium) *** TOP Q ***
# ----------------------------------------------------------------
#   grid = [["1","1","0","0","0"],
#           ["1","1","0","0","0"],
#           ["0","0","1","0","0"],
#           ["0","0","0","1","1"]]   ->  3
#
# STEP BY STEP:
#   1. Scan every cell
#   2. Found land "1"? -> islands += 1, then SINK the whole island
#      (DFS turns all connected "1"s into "0" so we never recount)
#
# TIME O(rows*cols)   SPACE O(rows*cols) worst recursion
# ----------------------------------------------------------------
def num_islands(grid):
    rows, cols = len(grid), len(grid[0])

    def sink(r, c):
        if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] != "1":
            return
        grid[r][c] = "0"
        sink(r + 1, c); sink(r - 1, c); sink(r, c + 1); sink(r, c - 1)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1
                sink(r, c)
    return count


# ----------------------------------------------------------------
# PROBLEM 2 - Clone Graph  (LeetCode #133, Medium)
# ----------------------------------------------------------------
# Deep-copy a connected undirected graph.
#
# KEY INSIGHT: old_to_new = {original node: its copy}
# It doubles as the "visited" set and stops infinite loops on cycles.
#
# STEP BY STEP:
#   clone(node):
#     if node in old_to_new -> return the existing copy
#     copy = Node(node.val); old_to_new[node] = copy   (BEFORE recursing!)
#     copy.neighbors = [clone(n) for n in node.neighbors]
#     return copy
#
# TIME O(V + E)   SPACE O(V)
# ----------------------------------------------------------------
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def clone_graph(node):
    if not node:
        return None
    old_to_new = {}

    def clone(n):
        if n in old_to_new:
            return old_to_new[n]
        copy = Node(n.val)
        old_to_new[n] = copy
        copy.neighbors = [clone(nb) for nb in n.neighbors]
        return copy

    return clone(node)


# ----------------------------------------------------------------
# PROBLEM 3 - Rotting Oranges  (LeetCode #994, Medium)
# ----------------------------------------------------------------
# 0 empty, 1 fresh, 2 rotten. Each minute rotten oranges rot their
# 4 neighbors. Minutes until no fresh remain (-1 if impossible).
#   [[2,1,1],[1,1,0],[0,1,1]]  ->  4
#
# STEP BY STEP (MULTI-SOURCE BFS):
#   1. Queue ALL rotten oranges at once; count fresh ones
#   2. Process level by level; each level = 1 minute
#   3. Each fresh neighbor -> make rotten, fresh -= 1, enqueue
#   4. Return minutes if fresh == 0 else -1
#
# TIME O(rows*cols)   SPACE O(rows*cols)
# ----------------------------------------------------------------
def oranges_rotting(grid):
    rows, cols = len(grid), len(grid[0])
    q = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                q.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1

    minutes = 0
    while q and fresh:
        for _ in range(len(q)):
            r, c = q.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    q.append((nr, nc))
        minutes += 1
    return minutes if fresh == 0 else -1


if __name__ == "__main__":
    g = [["1", "1", "0", "0", "0"], ["1", "1", "0", "0", "0"],
         ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]]
    assert num_islands(g) == 3
    assert num_islands([["1", "1", "1"], ["0", "1", "0"], ["1", "1", "1"]]) == 1

    # graph 1-2-3-4-1 (a square)
    n1, n2, n3, n4 = Node(1), Node(2), Node(3), Node(4)
    n1.neighbors = [n2, n4]; n2.neighbors = [n1, n3]
    n3.neighbors = [n2, n4]; n4.neighbors = [n1, n3]
    c1 = clone_graph(n1)
    assert c1 is not n1 and c1.val == 1
    assert [n.val for n in c1.neighbors] == [2, 4]
    assert c1.neighbors[0] is not n2
    assert c1.neighbors[0].neighbors[0] is c1          # cycle preserved

    assert oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4
    assert oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1
    assert oranges_rotting([[0, 2]]) == 0
    print("Day 24 - all tests passed")
