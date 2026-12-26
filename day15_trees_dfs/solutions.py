"""
================================================================
 DAY 15 - BINARY TREES: DFS / RECURSION
================================================================
PATTERN : Recursive DFS - "solve for children, combine at parent"
SIGNAL WORDS -> "depth", "height", "invert/mirror", "diameter",
                "path", "same tree"
MEMORY TRICK (the 3 questions for EVERY tree problem):
    1. BASE CASE   : what do I return for None?
    2. ASK CHILDREN: what do I need from left and right?
    3. COMBINE     : how do I build my answer from theirs?
TRICK #2: If the answer is NOT what you return upward (e.g.
diameter), keep a separate `best` variable and update it on the way.
================================================================
"""
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def build_tree(values):
    """Level-order list (LeetCode style, None = missing) -> tree."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    q, i = deque([root]), 1
    while q and i < len(values):
        node = q.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            q.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            q.append(node.right)
        i += 1
    return root


def tree_to_list(root):
    """Tree -> level-order list with trailing Nones removed."""
    out, q = [], deque([root])
    while q:
        node = q.popleft()
        if node:
            out.append(node.val)
            q.append(node.left)
            q.append(node.right)
        else:
            out.append(None)
    while out and out[-1] is None:
        out.pop()
    return out


# ----------------------------------------------------------------
# PROBLEM 1 - Maximum Depth of Binary Tree  (LeetCode #104, Easy)
# ----------------------------------------------------------------
#   [3,9,20,null,null,15,7]  ->  3
#
#   1. BASE   : None -> 0
#   2. ASK    : depth of left, depth of right
#   3. COMBINE: 1 + max(left, right)
# TIME O(n)   SPACE O(h) recursion stack
# ----------------------------------------------------------------
def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


# ----------------------------------------------------------------
# PROBLEM 2 - Invert Binary Tree  (LeetCode #226, Easy)
# ----------------------------------------------------------------
#   [4,2,7,1,3,6,9]  ->  [4,7,2,9,6,3,1]   (mirror image)
#
#   1. BASE   : None -> None
#   2. Swap left and right
#   3. Invert both subtrees
# TIME O(n)   SPACE O(h)
# ----------------------------------------------------------------
def invert_tree(root):
    if not root:
        return None
    root.left, root.right = root.right, root.left
    invert_tree(root.left)
    invert_tree(root.right)
    return root


# ----------------------------------------------------------------
# PROBLEM 3 - Diameter of Binary Tree  (LeetCode #543, Easy)
# ----------------------------------------------------------------
# Longest path (in EDGES) between any two nodes.
#   [1,2,3,4,5]  ->  3   (4 -> 2 -> 1 -> 3)
#
# KEY INSIGHT: the longest path THROUGH a node = left_height + right_height.
# But a parent can only use ONE side of this node, so:
#   RETURN upward : 1 + max(left, right)       (height)
#   UPDATE global : best = max(best, left + right)  (diameter)
#
# TIME O(n)   SPACE O(h)
# ----------------------------------------------------------------
def diameter_of_binary_tree(root):
    best = 0

    def height(node):
        nonlocal best
        if not node:
            return 0
        left = height(node.left)
        right = height(node.right)
        best = max(best, left + right)
        return 1 + max(left, right)

    height(root)
    return best


if __name__ == "__main__":
    assert max_depth(build_tree([3, 9, 20, None, None, 15, 7])) == 3
    assert max_depth(None) == 0

    assert tree_to_list(invert_tree(build_tree([4, 2, 7, 1, 3, 6, 9]))) == [4, 7, 2, 9, 6, 3, 1]
    assert tree_to_list(invert_tree(build_tree([2, 1, 3]))) == [2, 3, 1]

    assert diameter_of_binary_tree(build_tree([1, 2, 3, 4, 5])) == 3
    assert diameter_of_binary_tree(build_tree([1, 2])) == 1
    print("Day 15 - all tests passed")
