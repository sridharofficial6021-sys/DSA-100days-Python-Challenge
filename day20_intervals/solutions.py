"""
================================================================
 DAY 20 - INTERVALS
================================================================
PATTERN : Sort by START, then sweep left to right
SIGNAL WORDS -> "overlapping", "merge", "insert interval",
                "meeting rooms", "schedule", "free time"
MEMORY TRICKS:
    * "SORT BY START first - almost every interval problem begins here"
    * Two intervals [a,b] and [c,d] (sorted, a <= c) overlap if c <= b
    * Rooms needed -> "Min-heap of END times = rooms in use.
                       If the earliest-ending room is free, reuse it."
================================================================
"""
import heapq


# ----------------------------------------------------------------
# PROBLEM 1 - Merge Intervals  (LeetCode #56, Medium) *** VERY COMMON ***
# ----------------------------------------------------------------
#   [[1,3],[2,6],[8,10],[15,18]]  ->  [[1,6],[8,10],[15,18]]
#
# STEP BY STEP:
#   1. Sort by start
#   2. result = [first interval]
#   3. For each next [s, e]:
#        overlaps the last one (s <= last_end)? -> extend last_end = max(...)
#        else -> append as new interval
#
# TIME O(n log n)   SPACE O(n)
# ----------------------------------------------------------------
def merge_intervals(intervals):
    intervals.sort(key=lambda x: x[0])
    merged = []
    for s, e in intervals:
        if merged and s <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    return merged


# ----------------------------------------------------------------
# PROBLEM 2 - Insert Interval  (LeetCode #57, Medium)
# ----------------------------------------------------------------
# intervals are sorted and non-overlapping; insert new_interval.
#   [[1,2],[3,5],[6,7],[8,10],[12,16]], new=[4,8]
#   -> [[1,2],[3,10],[12,16]]
#
# STEP BY STEP (3 phases):
#   1. Add every interval that ENDS before new starts   (fully left)
#   2. Merge every interval that STARTS before new ends (overlapping):
#        s = min(s, cur_start), e = max(e, cur_end)
#      then add the merged [s, e]
#   3. Add everything left                              (fully right)
#
# TIME O(n)   SPACE O(n)
# ----------------------------------------------------------------
def insert_interval(intervals, new_interval):
    res = []
    i, n = 0, len(intervals)
    s, e = new_interval
    while i < n and intervals[i][1] < s:
        res.append(intervals[i])
        i += 1
    while i < n and intervals[i][0] <= e:
        s = min(s, intervals[i][0])
        e = max(e, intervals[i][1])
        i += 1
    res.append([s, e])
    res.extend(intervals[i:])
    return res


# ----------------------------------------------------------------
# PROBLEM 3 - Meeting Rooms II  (LeetCode #253, Medium)
# ----------------------------------------------------------------
# Minimum number of rooms needed.
#   [[0,30],[5,10],[15,20]]  ->  2
#
# STEP BY STEP:
#   1. Sort meetings by start
#   2. heap = end times of meetings currently using a room
#   3. For each meeting: if heap[0] <= start, that room is free ->
#      pop it (reuse). Push this meeting's end.
#   4. Answer = len(heap) (rooms ever needed at the same time)
#
# TIME O(n log n)   SPACE O(n)
# ----------------------------------------------------------------
def min_meeting_rooms(intervals):
    intervals.sort(key=lambda x: x[0])
    ends = []
    for s, e in intervals:
        if ends and ends[0] <= s:
            heapq.heappop(ends)
        heapq.heappush(ends, e)
    return len(ends)


if __name__ == "__main__":
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
    assert merge_intervals([[1, 4], [2, 3]]) == [[1, 4]]

    assert insert_interval([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
    assert insert_interval([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]) == [[1, 2], [3, 10], [12, 16]]
    assert insert_interval([], [5, 7]) == [[5, 7]]

    assert min_meeting_rooms([[0, 30], [5, 10], [15, 20]]) == 2
    assert min_meeting_rooms([[7, 10], [2, 4]]) == 1
    print("Day 20 - all tests passed")
