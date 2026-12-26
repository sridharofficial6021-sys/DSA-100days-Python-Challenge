# Pattern Templates Cheat Sheet (Python)

Revise this page the night before every interview. Each template is the skeleton; the day files show it applied.

---

## 1. Hash map (Day 1-3)
```python
seen = {}
for i, x in enumerate(nums):
    if target - x in seen:       # look up what you NEED
        return [seen[target - x], i]
    seen[x] = i                  # store what you've SEEN
```
**Prefix sum + map** (subarray sum = k):
```python
seen = {0: 1}; cur = count = 0
for x in nums:
    cur += x
    count += seen.get(cur - k, 0)
    seen[cur] = seen.get(cur, 0) + 1
```

## 2. Two pointers (Day 4-5)
```python
l, r = 0, len(a) - 1
while l < r:
    s = a[l] + a[r]
    if s == target: return [l, r]
    elif s < target: l += 1
    else: r -= 1
```

## 3. Sliding window (Day 6-7)
```python
left = 0
for right in range(len(s)):
    add(s[right])
    while window_is_invalid():
        remove(s[left]); left += 1
    best = max(best, right - left + 1)
```

## 4. Monotonic stack (Day 9)
```python
stack = []                         # indices still waiting for an answer
for i, x in enumerate(a):
    while stack and a[stack[-1]] < x:
        j = stack.pop(); ans[j] = x   # x is j's next greater
    stack.append(i)
```

## 5. Binary search (Day 10-11)
```python
# exact match
l, r = 0, n - 1
while l <= r:
    m = (l + r) // 2
    if a[m] == t: return m
    if a[m] < t: l = m + 1
    else: r = m - 1

# first value that works (binary search on the answer)
lo, hi = min_possible, max_possible
while lo < hi:
    mid = (lo + hi) // 2
    if feasible(mid): hi = mid
    else: lo = mid + 1
return lo
```

## 6. Linked list (Day 12-14)
```python
# reverse
prev, cur = None, head
while cur:
    nxt = cur.next; cur.next = prev; prev = cur; cur = nxt
# fast / slow (middle, cycle)
slow = fast = head
while fast and fast.next:
    slow = slow.next; fast = fast.next.next
# building a new list: always use a dummy
dummy = tail = ListNode()
```

## 7. Trees (Day 15-18)
```python
# DFS: base case, ask children, combine
def dfs(node):
    if not node: return 0
    L, R = dfs(node.left), dfs(node.right)
    best = max(best, L + R)        # track the global answer (nonlocal)
    return 1 + max(L, R)           # return what the PARENT needs

# BFS level order
q = deque([root])
while q:
    for _ in range(len(q)):        # one level
        node = q.popleft()
        if node.left: q.append(node.left)
        if node.right: q.append(node.right)

# iterative inorder (sorted order for a BST)
stack, node = [], root
while stack or node:
    while node: stack.append(node); node = node.left
    node = stack.pop(); visit(node); node = node.right
```

## 8. Heap (Day 19-20)
```python
import heapq
heapq.heappush(h, x); heapq.heappop(h); h[0]      # min-heap
heapq.heappush(h, -x)                              # max-heap trick
# k largest -> min-heap of size k
for x in nums:
    heapq.heappush(h, x)
    if len(h) > k: heapq.heappop(h)
```

## 9. Intervals (Day 20)
```python
intervals.sort(key=lambda x: x[0])
merged = []
for s, e in intervals:
    if merged and s <= merged[-1][1]:
        merged[-1][1] = max(merged[-1][1], e)
    else:
        merged.append([s, e])
```

## 10. Backtracking (Day 21-22)
```python
def backtrack(start, path):
    if is_solution(path):
        res.append(path[:]); return      # COPY the path
    for i in range(start, len(choices)):
        path.append(choices[i])          # choose
        backtrack(i + 1, path)           # explore (i = reuse allowed)
        path.pop()                       # un-choose
```

## 11. Trie (Day 23)
```python
root = {}
def insert(word):
    node = root
    for ch in word: node = node.setdefault(ch, {})
    node["$"] = True
```

## 12. Graphs (Day 24-26)
```python
# grid DFS
def dfs(r, c):
    if r < 0 or c < 0 or r >= R or c >= C or grid[r][c] != "1": return
    grid[r][c] = "0"
    for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)): dfs(r+dr, c+dc)

# BFS shortest steps
q = deque([(start, 0)]); seen = {start}
while q:
    node, d = q.popleft()
    if node == goal: return d
    for nb in graph[node]:
        if nb not in seen: seen.add(nb); q.append((nb, d + 1))

# topological sort (Kahn)
q = deque(i for i in range(n) if indeg[i] == 0)
while q:
    u = q.popleft(); order.append(u)
    for v in graph[u]:
        indeg[v] -= 1
        if indeg[v] == 0: q.append(v)
# len(order) < n  ->  cycle

# union-find
parent = list(range(n))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra == rb: return False      # already connected
    parent[ra] = rb; return True

# Dijkstra
dist = {}; h = [(0, src)]
while h:
    d, u = heapq.heappop(h)
    if u in dist: continue
    dist[u] = d
    for v, w in graph[u]:
        if v not in dist: heapq.heappush(h, (d + w, v))
```

## 13. Dynamic programming (Day 27-29)
```
1. STATE       dp[i] means ... (say it in words)
2. RECURRENCE  dp[i] = f(dp[i-1], dp[i-2], ...)
3. BASE        dp[0] = ...
4. ORDER       fill so every dependency is ready
```
```python
# top-down (easy to write first)
from functools import lru_cache
@lru_cache(None)
def solve(i): ...

# 0/1 knapsack: loop capacity BACKWARDS
for x in items:
    for cap in range(target, x - 1, -1):
        dp[cap] = dp[cap] or dp[cap - x]

# two strings
dp = [[0] * (m + 1) for _ in range(n + 1)]
# match -> diagonal + 1 ; no match -> best of top / left
```

## 14. Greedy & bits (Day 30)
```python
cur = best = nums[0]                 # Kadane
for x in nums[1:]:
    cur = max(x, cur + x); best = max(best, cur)

res = 0                              # single number
for x in nums: res ^= x
n & (n - 1)                          # drop the lowest set bit
```

---

## Python tools to know cold
```python
from collections import Counter, defaultdict, deque
from heapq import heappush, heappop, heapify, nlargest, nsmallest
from bisect import bisect_left, bisect_right
from functools import lru_cache
float("inf"), divmod(a, b), enumerate, zip, sorted(key=...), a[::-1]
```
