"""
================================================================
 DAY 18 - TREES (HARD) + SERIALIZATION
================================================================
PATTERNS: "Return one thing, track another", Preorder encoding
SIGNAL WORDS -> "maximum path sum", "serialize / deserialize",
                "is subtree"
MEMORY TRICKS:
    * Max path sum -> "Negative branch? Drop it (max with 0).
                       RETURN one arm, RECORD both arms + node."
    * Serialize -> "Preorder + '#' for None. Deserialize with an
                    iterator in the SAME preorder."
    * Subtree -> "At every node of the big tree, ask: same_tree?"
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
# PROBLEM 1 - Binary Tree Maximum Path Sum  (LeetCode #124, Hard)
# ----------------------------------------------------------------
#   [-10,9,20,null,null,15,7]  ->  42   (15 -> 20 -> 7)
#
# KEY INSIGHT (same shape as Diameter, Day 15):
#   gain(node) = best sum of a path going DOWN from node, one side only
#   left  = max(gain(left), 0)     # ignore negative branches
#   right = max(gain(right), 0)
#   RECORD: best = max(best, node.val + left + right)  # path bends here
#   RETURN: node.val + max(left, right)                # parent uses one arm
#
# TIME O(n)   SPACE O(h)
# ----------------------------------------------------------------
def max_path_sum(root):
    best = float("-inf")

    def gain(node):
        nonlocal best
        if not node:
            return 0
        left = max(gain(node.left), 0)
        right = max(gain(node.right), 0)
        best = max(best, node.val + left + right)
        return node.val + max(left, right)

    gain(root)
    return best


# ----------------------------------------------------------------
# PROBLEM 2 - Serialize and Deserialize Binary Tree  (LeetCode #297)
# ----------------------------------------------------------------
#   tree [1,2,3,null,null,4,5]  <->  "1,2,#,#,3,4,#,#,5,#,#"
#
# STEP BY STEP:
#   serialize  : preorder DFS; write val, or '#' for None
#   deserialize: split by ',', make an iterator, then
#       build(): v = next(it); '#' -> None
#                node = TreeNode(v); node.left = build(); node.right = build()
#
# WHY '#' MATTERS: the None markers make the preorder unambiguous.
# TIME O(n)   SPACE O(n)
# ----------------------------------------------------------------
def serialize(root):
    out = []

    def dfs(node):
        if not node:
            out.append("#")
            return
        out.append(str(node.val))
        dfs(node.left)
        dfs(node.right)

    dfs(root)
    return ",".join(out)


def deserialize(data):
    it = iter(data.split(","))

    def build():
        v = next(it)
        if v == "#":
            return None
        node = TreeNode(int(v))
        node.left = build()
        node.right = build()
        return node

    return build()


# ----------------------------------------------------------------
# PROBLEM 3 - Subtree of Another Tree  (LeetCode #572, Easy)
# ----------------------------------------------------------------
#   root = [3,4,5,1,2], sub = [4,1,2]  ->  True
#
# STEP BY STEP:
#   same(a, b): both None -> True; one None or values differ -> False;
#               else same(a.left, b.left) and same(a.right, b.right)
#   is_subtree(root, sub): root None -> False
#               same(root, sub) or is_subtree(left) or is_subtree(right)
#
# TIME O(n * m)   SPACE O(h)
# (Advanced: serialize both and do a string search -> O(n + m))
# ----------------------------------------------------------------
def is_same_tree(a, b):
    if not a and not b:
        return True
    if not a or not b or a.val != b.val:
        return False
    return is_same_tree(a.left, b.left) and is_same_tree(a.right, b.right)


def is_subtree(root, sub):
    if not root:
        return sub is None
    if is_same_tree(root, sub):
        return True
    return is_subtree(root.left, sub) or is_subtree(root.right, sub)


if __name__ == "__main__":
    assert max_path_sum(build_tree([1, 2, 3])) == 6
    assert max_path_sum(build_tree([-10, 9, 20, None, None, 15, 7])) == 42
    assert max_path_sum(build_tree([-3])) == -3

    t = build_tree([1, 2, 3, None, None, 4, 5])
    s = serialize(t)
    assert s == "1,2,#,#,3,4,#,#,5,#,#"
    assert tree_to_list(deserialize(s)) == [1, 2, 3, None, None, 4, 5]

    assert is_subtree(build_tree([3, 4, 5, 1, 2]), build_tree([4, 1, 2])) is True
    assert is_subtree(build_tree([3, 4, 5, 1, 2, None, None, None, None, 0]), build_tree([4, 1, 2])) is False
    print("Day 18 - all tests passed")
