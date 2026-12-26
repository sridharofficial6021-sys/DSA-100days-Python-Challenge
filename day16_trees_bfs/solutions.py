"""
================================================================
 DAY 16 - BINARY TREES: BFS (LEVEL ORDER) + BST PROPERTY
================================================================
PATTERNS: BFS with a queue, level by level; BST ordering
SIGNAL WORDS -> "level by level", "right side view", "zigzag",
                "minimum depth", "ancestor in a BST"
MEMORY TRICKS:
    * Level order -> "for _ in range(len(queue)) = process ONE level"
    * BST -> "left < node < right. Both smaller? go LEFT.
              Both bigger? go RIGHT. Otherwise I'm the split = answer."
BFS TEMPLATE:
    q = deque([root])
    while q:
        for _ in range(len(q)):        # exactly one level
            node = q.popleft()
            ... use node ...
            if node.left:  q.append(node.left)
            if node.right: q.append(node.right)
================================================================
"""
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def build_tree(values):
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


# ----------------------------------------------------------------
# PROBLEM 1 - Binary Tree Level Order Traversal  (LeetCode #102)
# ----------------------------------------------------------------
#   [3,9,20,null,null,15,7]  ->  [[3],[9,20],[15,7]]
#
# STEP BY STEP:
#   1. queue = [root]
#   2. While queue: size = len(queue) -> pop exactly `size` nodes,
#      collect their values into one level, push their children
#   3. Append the level list to the result
#
# TIME O(n)   SPACE O(width)
# ----------------------------------------------------------------
def level_order(root):
    if not root:
        return []
    res, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        res.append(level)
    return res


# ----------------------------------------------------------------
# PROBLEM 2 - Binary Tree Right Side View  (LeetCode #199, Medium)
# ----------------------------------------------------------------
# Values you see standing on the right side, top to bottom.
#   [1,2,3,null,5,null,4]  ->  [1,3,4]
#
# KEY INSIGHT: it's just level order -> take the LAST node of
# every level.
# TIME O(n)   SPACE O(width)
# ----------------------------------------------------------------
def right_side_view(root):
    if not root:
        return []
    res, q = [], deque([root])
    while q:
        size = len(q)
        for i in range(size):
            node = q.popleft()
            if i == size - 1:
                res.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
    return res


# ----------------------------------------------------------------
# PROBLEM 3 - Lowest Common Ancestor of a BST  (LeetCode #235)
# ----------------------------------------------------------------
#   BST [6,2,8,0,4,7,9,null,null,3,5]
#   p=2, q=8 -> 6       p=2, q=4 -> 2  (a node can be its own ancestor)
#
# STEP BY STEP:
#   node = root
#   if p and q both < node.val -> go left
#   if p and q both > node.val -> go right
#   else -> they split here (or one equals node) -> answer
#
# (Here p, q are VALUES. On LeetCode they are nodes - use p.val.)
# TIME O(h)   SPACE O(1)
# ----------------------------------------------------------------
def lowest_common_ancestor_bst(root, p, q):
    node = root
    while node:
        if p < node.val and q < node.val:
            node = node.left
        elif p > node.val and q > node.val:
            node = node.right
        else:
            return node.val
    return None


if __name__ == "__main__":
    assert level_order(build_tree([3, 9, 20, None, None, 15, 7])) == [[3], [9, 20], [15, 7]]
    assert level_order(None) == []

    assert right_side_view(build_tree([1, 2, 3, None, 5, None, 4])) == [1, 3, 4]
    assert right_side_view(build_tree([1, 2])) == [1, 2]

    bst = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    assert lowest_common_ancestor_bst(bst, 2, 8) == 6
    assert lowest_common_ancestor_bst(bst, 2, 4) == 2
    assert lowest_common_ancestor_bst(bst, 3, 5) == 4
    print("Day 16 - all tests passed")
