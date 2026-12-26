"""
================================================================
 DAY 25 - TOPOLOGICAL SORT, UNION-FIND, BFS SHORTEST PATH
================================================================
PATTERNS:
    * Topological sort (Kahn's BFS) -> ordering with dependencies
    * Union-Find (Disjoint Set)    -> are two nodes already connected?
    * BFS on an implicit graph     -> fewest steps / transformations
SIGNAL WORDS -> "prerequisites", "order of tasks", "detect cycle in
                directed graph", "redundant edge", "connected
                components", "shortest transformation"
MEMORY TRICKS:
    * Kahn: "Start with nodes that have NO prerequisites (indegree 0).
             Taking a course lowers its dependents' indegree."
             Processed count < n  ->  there is a CYCLE.
    * Union-Find: "find = who's your boss? union = merge two bosses.
                   Same boss already -> this edge makes a cycle."
================================================================
"""
from collections import defaultdict, deque


# ----------------------------------------------------------------
# PROBLEM 1 - Course Schedule I & II  (LeetCode #207 / #210, Medium)
# ----------------------------------------------------------------
# prerequisites [a, b] means: take b BEFORE a.
#   n=2, [[1,0]]        -> possible, order [0,1]
#   n=2, [[1,0],[0,1]]  -> impossible (cycle)
#
# STEP BY STEP (Kahn's algorithm):
#   1. Build graph b -> a and indegree[a] += 1
#   2. Queue every course with indegree 0
#   3. Pop course, add to order; for each next course:
#        indegree -= 1; if it becomes 0 -> enqueue
#   4. len(order) == n ? valid order : cycle
#
# TIME O(V + E)   SPACE O(V + E)
# ----------------------------------------------------------------
def find_order(num_courses, prerequisites):
    graph = defaultdict(list)
    indegree = [0] * num_courses
    for a, b in prerequisites:
        graph[b].append(a)
        indegree[a] += 1

    q = deque(i for i in range(num_courses) if indegree[i] == 0)
    order = []
    while q:
        course = q.popleft()
        order.append(course)
        for nxt in graph[course]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                q.append(nxt)
    return order if len(order) == num_courses else []


def can_finish(num_courses, prerequisites):
    return len(find_order(num_courses, prerequisites)) == num_courses


# ----------------------------------------------------------------
# PROBLEM 2 - Redundant Connection  (LeetCode #684, Medium)
# ----------------------------------------------------------------
# A tree plus ONE extra edge. Return the edge that creates the cycle
# (the last one in input order).
#   [[1,2],[1,3],[2,3]]  ->  [2,3]
#
# STEP BY STEP (Union-Find):
#   parent[i] = i initially
#   find(x): follow parents to the root (path compression on the way)
#   For each edge (a, b):
#     if find(a) == find(b) -> already connected -> this edge is extra
#     else union them: parent[root_a] = root_b
#
# TIME ~O(n * alpha(n)) (almost O(n))   SPACE O(n)
# ----------------------------------------------------------------
def find_redundant_connection(edges):
    parent = list(range(len(edges) + 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]     # path compression
            x = parent[x]
        return x

    for a, b in edges:
        ra, rb = find(a), find(b)
        if ra == rb:
            return [a, b]
        parent[ra] = rb
    return []


# ----------------------------------------------------------------
# PROBLEM 3 - Word Ladder  (LeetCode #127, Hard)
# ----------------------------------------------------------------
# Fewest words from begin to end, changing 1 letter at a time,
# every word must be in word_list. Count includes both ends.
#   "hit" -> "cog", ["hot","dot","dog","lot","log","cog"] -> 5
#   hit -> hot -> dot -> dog -> cog
#
# KEY INSIGHT: words are nodes, a 1-letter change is an edge.
# FEWEST steps in an unweighted graph -> BFS.
#
# STEP BY STEP:
#   1. Pattern buckets: "h*t" -> [hot, hit], "*ot" -> [hot,dot,lot]
#      (words sharing a pattern are neighbors)
#   2. BFS from begin, with (word, steps); mark visited
#   3. First time we pop end_word -> return steps
#
# TIME O(N * L^2)   SPACE O(N * L)
# ----------------------------------------------------------------
def ladder_length(begin, end, word_list):
    words = set(word_list)
    if end not in words:
        return 0
    L = len(begin)
    buckets = defaultdict(list)
    for w in words | {begin}:
        for i in range(L):
            buckets[w[:i] + "*" + w[i + 1:]].append(w)

    q = deque([(begin, 1)])
    visited = {begin}
    while q:
        word, steps = q.popleft()
        if word == end:
            return steps
        for i in range(L):
            for nb in buckets[word[:i] + "*" + word[i + 1:]]:
                if nb not in visited:
                    visited.add(nb)
                    q.append((nb, steps + 1))
    return 0


if __name__ == "__main__":
    assert can_finish(2, [[1, 0]]) is True
    assert can_finish(2, [[1, 0], [0, 1]]) is False
    assert find_order(2, [[1, 0]]) == [0, 1]
    order = find_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]])
    assert order[0] == 0 and order[-1] == 3

    assert find_redundant_connection([[1, 2], [1, 3], [2, 3]]) == [2, 3]
    assert find_redundant_connection([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]) == [1, 4]

    assert ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]) == 5
    assert ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) == 0
    print("Day 25 - all tests passed")
