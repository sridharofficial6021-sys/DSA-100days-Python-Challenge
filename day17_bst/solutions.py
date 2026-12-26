"""
================================================================
 DAY 17 - BINARY SEARCH TREES + TREE CONSTRUCTION
================================================================
PATTERNS: DFS with bounds, Inorder traversal, Divide & conquer
SIGNAL WORDS -> "valid BST", "kth smallest", "sorted order of a BST",
                "build tree from traversals"
MEMORY TRICKS:
    * "INORDER of a BST = SORTED order"  (left, node, right)
    * Validate BST -> "pass down a (low, high) window; every node
                       must fit strictly inside it"
    * Build tree -> "PREORDER gives the ROOT, INORDER splits LEFT | RIGHT"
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


def tree_to_list(root):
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
# PROBLEM 1 - Validate Binary Search Tree  (LeetCode #98, Medium)
# ----------------------------------------------------------------
#   [2,1,3] -> True       [5,1,4,null,null,3,6] -> False
#
# COMMON MISTAKE: only checking node.left.val < node.val < node.right.val.
# In [5,1,4,null,null,3,6] node 3 sits in 5's RIGHT subtree but 3 < 5.
#
# STEP BY STEP:
#   valid(node, low, high):
#     None -> True
#     if not (low < node.val < high) -> False
#     left  must be in (low, node.val)
#     right must be in (node.val, high)
#
# TIME O(n)   SPACE O(h)
# ----------------------------------------------------------------
def is_valid_bst(root):
    def valid(node, low, high):
        if not node:
            return True
        if not (low < node.val < high):
            return False
        return valid(node.left, low, node.val) and valid(node.right, node.val, high)

    return valid(root, float("-inf"), float("inf"))


# ----------------------------------------------------------------
# PROBLEM 2 - Kth Smallest Element in a BST  (LeetCode #230, Medium)
# ----------------------------------------------------------------
#   [3,1,4,null,2], k=1 -> 1
#
# KEY INSIGHT: inorder visits values in sorted order -> stop at k-th.
#
# ITERATIVE INORDER (learn this template!):
#   stack, node = [], root
#   while stack or node:
#       while node: stack.append(node); node = node.left   # go far left
#       node = stack.pop()                                 # visit
#       ... k -= 1, if k == 0 return node.val
#       node = node.right                                  # then right
#
# TIME O(h + k)   SPACE O(h)
# ----------------------------------------------------------------
def kth_smallest(root, k):
    stack, node = [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right
    return None


# ----------------------------------------------------------------
# PROBLEM 3 - Construct Binary Tree from Preorder and Inorder
#             (LeetCode #105, Medium)
# ----------------------------------------------------------------
#   preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
#   -> [3,9,20,null,null,15,7]
#
# KEY INSIGHT:
#   preorder[0] is the ROOT (3).
#   In inorder, everything LEFT of 3 is the left subtree ([9]),
#   everything RIGHT of it is the right subtree ([15,20,7]).
#
# STEP BY STEP:
#   1. idx = {value: position in inorder}  (O(1) split lookups)
#   2. Pointer pre_i walks through preorder, taking the next root
#   3. helper(lo, hi) builds the tree for inorder[lo..hi]:
#        root = preorder[pre_i]; pre_i += 1
#        mid = idx[root]
#        left  = helper(lo, mid-1)   <- build LEFT first (preorder order!)
#        right = helper(mid+1, hi)
#
# TIME O(n)   SPACE O(n)
# ----------------------------------------------------------------
def build_from_pre_in(preorder, inorder):
    idx = {v: i for i, v in enumerate(inorder)}
    pre_i = 0

    def helper(lo, hi):
        nonlocal pre_i
        if lo > hi:
            return None
        val = preorder[pre_i]
        pre_i += 1
        node = TreeNode(val)
        mid = idx[val]
        node.left = helper(lo, mid - 1)
        node.right = helper(mid + 1, hi)
        return node

    return helper(0, len(inorder) - 1)


if __name__ == "__main__":
    assert is_valid_bst(build_tree([2, 1, 3])) is True
    assert is_valid_bst(build_tree([5, 1, 4, None, None, 3, 6])) is False
    assert is_valid_bst(build_tree([5, 4, 6, None, None, 3, 7])) is False

    assert kth_smallest(build_tree([3, 1, 4, None, 2]), 1) == 1
    assert kth_smallest(build_tree([5, 3, 6, 2, 4, None, None, 1]), 3) == 3

    t = build_from_pre_in([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
    assert tree_to_list(t) == [3, 9, 20, None, None, 15, 7]
    print("Day 17 - all tests passed")
