"""
================================================================
 DAY 19 - HEAP / PRIORITY QUEUE
================================================================
PATTERN : heapq (Python's heap is a MIN-heap)
SIGNAL WORDS -> "kth largest/smallest", "top k", "closest k",
                "median of a stream", "always process the smallest"
MEMORY TRICKS:
    * "K LARGEST -> keep a MIN-heap of size k (the root is the
       k-th largest; anything smaller gets kicked out)"
    * "K SMALLEST -> keep a MAX-heap of size k (store negatives)"
    * Median -> "TWO heaps: max-heap for the small half,
                 min-heap for the big half, sizes differ by <= 1"
PYTHON CHEATS:
    heapq.heappush(h, x); heapq.heappop(h); h[0] = smallest
    max-heap: push -x, pop and negate
    heapq.heapify(list) is O(n)
================================================================
"""
import heapq


# ----------------------------------------------------------------
# PROBLEM 1 - Kth Largest Element in a Stream  (LeetCode #703, Easy)
# ----------------------------------------------------------------
#   k=3, nums=[4,5,8,2]; add(3)->4, add(5)->5, add(10)->5,
#   add(9)->8, add(4)->8
#
# STEP BY STEP:
#   1. Keep a min-heap of the k largest values seen
#   2. add(x): push x; if size > k pop the smallest
#   3. Answer = heap[0]
#
# TIME O(log k) per add   SPACE O(k)
# ----------------------------------------------------------------
class KthLargest:
    def __init__(self, k, nums):
        self.k = k
        self.heap = []
        for x in nums:
            self.add(x)

    def add(self, val):
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]


# ----------------------------------------------------------------
# PROBLEM 2 - K Closest Points to Origin  (LeetCode #973, Medium)
# ----------------------------------------------------------------
#   points = [[3,3],[5,-1],[-2,4]], k = 2  ->  [[3,3],[-2,4]]
#
# KEY INSIGHT: compare x*x + y*y (no need for sqrt).
# Keep a MAX-heap of size k (push negative distance). When it grows
# past k, pop the FARTHEST one.
#
# Alternative one-liner: heapq.nsmallest(k, points, key=...)
# TIME O(n log k)   SPACE O(k)
# ----------------------------------------------------------------
def k_closest(points, k):
    heap = []
    for x, y in points:
        d = x * x + y * y
        heapq.heappush(heap, (-d, x, y))
        if len(heap) > k:
            heapq.heappop(heap)          # removes the farthest
    return [[x, y] for _, x, y in heap]


# ----------------------------------------------------------------
# PROBLEM 3 - Find Median from Data Stream  (LeetCode #295, Hard)
# ----------------------------------------------------------------
#   addNum(1), addNum(2) -> median 1.5; addNum(3) -> median 2
#
# DESIGN:
#   small = MAX-heap (negated) holding the smaller half
#   large = MIN-heap holding the larger half
#   Rule: len(small) == len(large) or len(small) == len(large) + 1
#
# STEP BY STEP for addNum(x):
#   1. push x into small
#   2. move small's biggest into large   (keeps order: small <= large)
#   3. if large got bigger than small, move large's smallest back
# findMedian:
#   odd count -> top of small; even -> average of both tops
#
# TIME addNum O(log n), findMedian O(1)   SPACE O(n)
# ----------------------------------------------------------------
class MedianFinder:
    def __init__(self):
        self.small = []      # max-heap via negatives
        self.large = []      # min-heap

    def add_num(self, x):
        heapq.heappush(self.small, -x)
        heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def find_median(self):
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2


if __name__ == "__main__":
    kth = KthLargest(3, [4, 5, 8, 2])
    assert [kth.add(v) for v in [3, 5, 10, 9, 4]] == [4, 5, 5, 8, 8]

    assert sorted(k_closest([[1, 3], [-2, 2]], 1)) == [[-2, 2]]
    assert sorted(k_closest([[3, 3], [5, -1], [-2, 4]], 2)) == [[-2, 4], [3, 3]]

    mf = MedianFinder()
    mf.add_num(1); mf.add_num(2)
    assert mf.find_median() == 1.5
    mf.add_num(3)
    assert mf.find_median() == 2.0
    print("Day 19 - all tests passed")
