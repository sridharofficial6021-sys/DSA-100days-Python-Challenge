"""
================================================================
 DAY 13 - LINKED LIST (Part 2) + LRU CACHE DESIGN
================================================================
PATTERNS: Gap pointers, Split-Reverse-Merge, HashMap + Doubly LL
SIGNAL WORDS -> "nth from end", "reorder", "O(1) get & put cache"
MEMORY TRICKS:
    * Nth from end -> "Give fast a HEAD START of n, then walk together"
    * Reorder list -> "FIND middle, REVERSE 2nd half, MERGE alternately"
    * LRU Cache    -> "Dict for O(1) FIND, doubly linked list for
                       O(1) MOVE/REMOVE. Recent at tail, oldest at head."
================================================================
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build(values):
    dummy = cur = ListNode()
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


# ----------------------------------------------------------------
# PROBLEM 1 - Remove Nth Node From End  (LeetCode #19, Medium)
# ----------------------------------------------------------------
#   1->2->3->4->5, n = 2  ->  1->2->3->5
#
# STEP BY STEP:
#   1. dummy -> head (handles removing the head itself)
#   2. Move fast n+1 steps from dummy
#   3. Move slow and fast together until fast is None
#      -> slow stops just BEFORE the node to delete
#   4. slow.next = slow.next.next
#
# TIME O(n) one pass   SPACE O(1)
# ----------------------------------------------------------------
def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    slow = fast = dummy
    for _ in range(n + 1):
        fast = fast.next
    while fast:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
    return dummy.next


# ----------------------------------------------------------------
# PROBLEM 2 - Reorder List  (LeetCode #143, Medium)
# ----------------------------------------------------------------
#   1->2->3->4->5  ->  1->5->2->4->3   (L0, Ln, L1, Ln-1, ...)
#
# STEP BY STEP (combines 3 classic skills):
#   1. FIND MIDDLE with slow/fast    -> first half 1->2->3
#   2. CUT and REVERSE second half  -> 5->4
#   3. MERGE alternately            -> 1->5->2->4->3
#
# TIME O(n)   SPACE O(1)
# ----------------------------------------------------------------
def reorder_list(head):
    if not head or not head.next:
        return head
    # 1. middle
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    # 2. reverse second half
    second = slow.next
    slow.next = None
    prev = None
    while second:
        nxt = second.next
        second.next = prev
        prev = second
        second = nxt
    # 3. merge
    first, second = head, prev
    while second:
        t1, t2 = first.next, second.next
        first.next = second
        second.next = t1
        first, second = t1, t2
    return head


# ----------------------------------------------------------------
# PROBLEM 3 - LRU Cache  (LeetCode #146, Medium) *** TOP DESIGN Q ***
# ----------------------------------------------------------------
# get(key) and put(key, value) in O(1). When full, evict the
# Least Recently Used key.
#
# DESIGN:
#   map : key -> node                 (O(1) lookup)
#   doubly linked list with sentinels:
#     head <-> [oldest] <-> ... <-> [newest] <-> tail
#
# STEP BY STEP:
#   get: missing -> -1. Else unlink node, re-add at tail, return val
#   put: if key exists unlink old node. Add new node at tail.
#        If size > capacity: remove head.next (the LRU) from list + map
#
# SHORTCUT (mention in interview, then code the real one):
#   collections.OrderedDict with move_to_end() and popitem(last=False)
# TIME O(1) per op   SPACE O(capacity)
# ----------------------------------------------------------------
class _Node:
    def __init__(self, key=0, val=0):
        self.key, self.val = key, val
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.map = {}
        self.head, self.tail = _Node(), _Node()     # sentinels
        self.head.next, self.tail.prev = self.tail, self.head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_end(self, node):
        last = self.tail.prev
        last.next = node
        node.prev = last
        node.next = self.tail
        self.tail.prev = node

    def get(self, key):
        if key not in self.map:
            return -1
        node = self.map[key]
        self._remove(node)
        self._add_to_end(node)          # now most recently used
        return node.val

    def put(self, key, value):
        if key in self.map:
            self._remove(self.map[key])
        node = _Node(key, value)
        self.map[key] = node
        self._add_to_end(node)
        if len(self.map) > self.cap:
            lru = self.head.next
            self._remove(lru)
            del self.map[lru.key]


if __name__ == "__main__":
    assert to_list(remove_nth_from_end(build([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert to_list(remove_nth_from_end(build([1]), 1)) == []
    assert to_list(remove_nth_from_end(build([1, 2]), 2)) == [2]

    assert to_list(reorder_list(build([1, 2, 3, 4]))) == [1, 4, 2, 3]
    assert to_list(reorder_list(build([1, 2, 3, 4, 5]))) == [1, 5, 2, 4, 3]

    c = LRUCache(2)
    c.put(1, 1); c.put(2, 2)
    assert c.get(1) == 1
    c.put(3, 3)                     # evicts 2
    assert c.get(2) == -1
    c.put(4, 4)                     # evicts 1
    assert c.get(1) == -1
    assert c.get(3) == 3
    assert c.get(4) == 4
    print("Day 13 - all tests passed")
