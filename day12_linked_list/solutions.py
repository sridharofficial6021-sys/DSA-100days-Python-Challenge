"""
================================================================
 DAY 12 - LINKED LIST (Part 1)
================================================================
PATTERNS: Pointer re-wiring, Dummy node, Fast & Slow pointers
SIGNAL WORDS -> "reverse", "merge", "cycle", "middle", "nth from end"
MEMORY TRICKS:
    * Reverse   -> "prev, curr, nxt : SAVE next, FLIP arrow, MOVE both"
    * Build new list -> "Always start with a DUMMY node" (no head checks)
    * Cycle / middle -> "Tortoise (1 step) and Hare (2 steps)"
================================================================
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build(values):
    """[1,2,3] -> 1->2->3 (helper for tests)"""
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
# PROBLEM 1 - Reverse Linked List  (LeetCode #206, Easy) *** MUST KNOW ***
# ----------------------------------------------------------------
#   1->2->3->4->5  ->  5->4->3->2->1
#
# STEP BY STEP (draw boxes on paper!):
#   prev = None, curr = head
#   while curr:
#       nxt = curr.next      # 1. SAVE the rest of the list
#       curr.next = prev     # 2. FLIP the arrow backwards
#       prev = curr          # 3. MOVE prev forward
#       curr = nxt           # 4. MOVE curr forward
#   return prev              # prev is the new head
#
# RECURSIVE version: reverse the rest, then head.next.next = head
# TIME O(n)   SPACE O(1)
# ----------------------------------------------------------------
def reverse_list(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


# ----------------------------------------------------------------
# PROBLEM 2 - Merge Two Sorted Lists  (LeetCode #21, Easy)
# ----------------------------------------------------------------
#   1->2->4  +  1->3->4  ->  1->1->2->3->4->4
#
# STEP BY STEP:
#   1. dummy = tail = ListNode()
#   2. While both lists have nodes: attach the SMALLER one to tail,
#      advance that list and tail
#   3. Attach whatever is left (only one list can remain)
#   4. Return dummy.next
#
# TIME O(n + m)   SPACE O(1)
# ----------------------------------------------------------------
def merge_two_lists(l1, l2):
    dummy = tail = ListNode()
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next, l1 = l1, l1.next
        else:
            tail.next, l2 = l2, l2.next
        tail = tail.next
    tail.next = l1 or l2
    return dummy.next


# ----------------------------------------------------------------
# PROBLEM 3 - Linked List Cycle  (LeetCode #141, Easy)
# ----------------------------------------------------------------
# Does the list loop back on itself?
#
# KEY INSIGHT (Floyd's algorithm): slow moves 1, fast moves 2.
# If there is a cycle, fast laps slow and they MEET.
# If fast reaches None, there is no cycle.
#
# (Easy alternative: a set of visited nodes -> O(n) space)
# TIME O(n)   SPACE O(1)
# ----------------------------------------------------------------
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


if __name__ == "__main__":
    assert to_list(reverse_list(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse_list(build([]))) == []

    assert to_list(merge_two_lists(build([1, 2, 4]), build([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert to_list(merge_two_lists(build([]), build([0]))) == [0]

    head = build([3, 2, 0, -4])
    assert has_cycle(head) is False
    head.next.next.next.next = head.next        # -4 points back to 2
    assert has_cycle(head) is True
    print("Day 12 - all tests passed")
