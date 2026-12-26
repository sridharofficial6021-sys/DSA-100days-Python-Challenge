"""
================================================================
 DAY 14 - LINKED LIST (Part 3) + WEEK-2 REVISION DAY
================================================================
PATTERNS: Min-Heap merge, Carry arithmetic, Floyd on an array
SIGNAL WORDS -> "merge k sorted", "numbers stored as lists",
                "find duplicate without modifying, O(1) space"
MEMORY TRICKS:
    * K sorted things -> "Heap holds the FRONT of every list"
    * Add numbers -> "digit = total % 10, carry = total // 10,
                      loop while l1 OR l2 OR carry"
    * Duplicate in [1..n] -> "Treat value as a NEXT pointer:
                              the duplicate is the cycle entrance"
REVISION: re-solve Day 12 & 13 problems from memory today.
================================================================
"""
import heapq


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
# PROBLEM 1 - Merge k Sorted Lists  (LeetCode #23, Hard)
# ----------------------------------------------------------------
#   [1->4->5, 1->3->4, 2->6]  ->  1->1->2->3->4->4->5->6
#
# STEP BY STEP:
#   1. Push (head.val, i, head) for each non-empty list
#      (i breaks ties - ListNodes can't be compared)
#   2. Pop the smallest, attach to tail
#   3. If that node has a next, push it
#
# TIME O(N log k)  N = total nodes   SPACE O(k)
# ----------------------------------------------------------------
def merge_k_lists(lists):
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
    dummy = tail = ListNode()
    while heap:
        _, i, node = heapq.heappop(heap)
        tail.next = node
        tail = node
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next


# ----------------------------------------------------------------
# PROBLEM 2 - Add Two Numbers  (LeetCode #2, Medium)
# ----------------------------------------------------------------
# Digits stored in REVERSE order.  342 + 465 = 807
#   [2,4,3] + [5,6,4]  ->  [7,0,8]
#
# STEP BY STEP:
#   1. dummy, carry = 0
#   2. while l1 or l2 or carry:
#         total = (l1.val or 0) + (l2.val or 0) + carry
#         new node with total % 10, carry = total // 10
#
# TIME O(max(n, m))   SPACE O(max(n, m))
# ----------------------------------------------------------------
def add_two_numbers(l1, l2):
    dummy = tail = ListNode()
    carry = 0
    while l1 or l2 or carry:
        total = carry
        if l1:
            total += l1.val
            l1 = l1.next
        if l2:
            total += l2.val
            l2 = l2.next
        carry, digit = divmod(total, 10)
        tail.next = ListNode(digit)
        tail = tail.next
    return dummy.next


# ----------------------------------------------------------------
# PROBLEM 3 - Find the Duplicate Number  (LeetCode #287, Medium)
# ----------------------------------------------------------------
# n+1 numbers in range [1, n], exactly one repeated. O(1) space,
# don't modify the array.
#   [1,3,4,2,2] -> 2      [3,1,3,4,2] -> 3
#
# KEY INSIGHT: treat i -> nums[i] as a linked list "next" pointer.
# Two indices point to the duplicate value -> there's a CYCLE and
# the duplicate is where the cycle begins.
#
# STEP BY STEP (Floyd, 2 phases):
#   Phase 1: slow = nums[slow], fast = nums[nums[fast]] until they meet
#   Phase 2: reset one pointer to the start, move both 1 step at a
#            time; where they meet = cycle entrance = duplicate
#
# TIME O(n)   SPACE O(1)
# ----------------------------------------------------------------
def find_duplicate(nums):
    slow = fast = nums[0]
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow


if __name__ == "__main__":
    lists = [build([1, 4, 5]), build([1, 3, 4]), build([2, 6])]
    assert to_list(merge_k_lists(lists)) == [1, 1, 2, 3, 4, 4, 5, 6]
    assert to_list(merge_k_lists([])) == []

    assert to_list(add_two_numbers(build([2, 4, 3]), build([5, 6, 4]))) == [7, 0, 8]
    assert to_list(add_two_numbers(build([9] * 7), build([9] * 4))) == [8, 9, 9, 9, 0, 0, 0, 1]

    assert find_duplicate([1, 3, 4, 2, 2]) == 2
    assert find_duplicate([3, 1, 3, 4, 2]) == 3
    assert find_duplicate([3, 3, 3, 3, 3]) == 3
    print("Day 14 - all tests passed")
