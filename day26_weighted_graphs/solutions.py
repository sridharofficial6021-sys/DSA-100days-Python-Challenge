"""
================================================================
 DAY 26 - WEIGHTED GRAPHS: DIJKSTRA, PRIM, BELLMAN-FORD
================================================================
PATTERNS:
    * Dijkstra     -> shortest path, NON-negative weights (heap)
    * Prim's MST   -> cheapest way to connect ALL nodes (heap)
    * Bellman-Ford -> shortest path with at most K edges / negatives
SIGNAL WORDS -> "minimum time/cost from source", "network delay",
                "connect all points minimum cost", "at most k stops"
MEMORY TRICKS:
    * Dijkstra = "BFS with a heap: always expand the CHEAPEST
                  known node. First pop of a node = its final cost."
    * Prim     = "Grow one tree; always add the cheapest edge leaving it"
    * K stops  = "Relax all edges k+1 times, using a COPY of last
                  round's costs so one round = one more edge"
DIJKSTRA TEMPLATE:
    dist = {}; heap = [(0, src)]
    while heap:
        d, u = heappop(heap)
        if u in dist: continue
        dist[u] = d
        for v, w in graph[u]:
            if v not in dist: heappush(heap, (d + w, v))
================================================================
"""
import heapq
from collections import defaultdict


# ----------------------------------------------------------------
# PROBLEM 1 - Network Delay Time  (LeetCode #743, Medium)
# ----------------------------------------------------------------
# times[i] = (u, v, w). Signal starts at k. Time for ALL n nodes to
# receive it, or -1.
#   times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2  ->  2
#
# STEP BY STEP:
#   1. Build adjacency list
#   2. Dijkstra from k -> dist to every reachable node
#   3. If fewer than n nodes reached -> -1, else max(dist)
#
# TIME O(E log V)   SPACE O(V + E)
# ----------------------------------------------------------------
def network_delay_time(times, n, k):
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))

    dist = {}
    heap = [(0, k)]
    while heap:
        d, u = heapq.heappop(heap)
        if u in dist:
            continue
        dist[u] = d
        for v, w in graph[u]:
            if v not in dist:
                heapq.heappush(heap, (d + w, v))
    return max(dist.values()) if len(dist) == n else -1


# ----------------------------------------------------------------
# PROBLEM 2 - Min Cost to Connect All Points  (LeetCode #1584, Medium)
# ----------------------------------------------------------------
# Cost between points = Manhattan distance |x1-x2| + |y1-y2|.
#   [[0,0],[2,2],[3,10],[5,2],[7,0]]  ->  20
#
# STEP BY STEP (Prim):
#   1. heap = [(0, point 0)], visited = {}
#   2. Pop cheapest; skip if visited; else add cost, mark visited
#   3. Push edges from it to every unvisited point
#   4. Stop when all n points visited
#
# TIME O(n^2 log n)   SPACE O(n^2)
# (Kruskal alternative: sort all edges + Union-Find from Day 25)
# ----------------------------------------------------------------
def min_cost_connect_points(points):
    n = len(points)
    visited = set()
    heap = [(0, 0)]
    total = 0
    while len(visited) < n:
        cost, i = heapq.heappop(heap)
        if i in visited:
            continue
        visited.add(i)
        total += cost
        xi, yi = points[i]
        for j in range(n):
            if j not in visited:
                xj, yj = points[j]
                heapq.heappush(heap, (abs(xi - xj) + abs(yi - yj), j))
    return total


# ----------------------------------------------------------------
# PROBLEM 3 - Cheapest Flights Within K Stops  (LeetCode #787, Medium)
# ----------------------------------------------------------------
#   n=4, flights=[[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]]
#   src=0, dst=3, k=1  ->  700   (0 -> 1 -> 3)
#
# WHY NOT PLAIN DIJKSTRA? The cheapest path might use too many stops.
#
# STEP BY STEP (Bellman-Ford limited to k+1 edges):
#   1. cost = [inf]*n; cost[src] = 0
#   2. Repeat k+1 times:
#        tmp = cost.copy()
#        for u, v, w in flights:
#           if cost[u] + w < tmp[v]: tmp[v] = cost[u] + w
#        cost = tmp
#   3. Return cost[dst] or -1
#   (The COPY makes sure each round adds at most one more flight.)
#
# TIME O(k * E)   SPACE O(n)
# ----------------------------------------------------------------
def find_cheapest_price(n, flights, src, dst, k):
    INF = float("inf")
    cost = [INF] * n
    cost[src] = 0
    for _ in range(k + 1):
        tmp = cost[:]
        for u, v, w in flights:
            if cost[u] != INF and cost[u] + w < tmp[v]:
                tmp[v] = cost[u] + w
        cost = tmp
    return -1 if cost[dst] == INF else cost[dst]


if __name__ == "__main__":
    assert network_delay_time([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2) == 2
    assert network_delay_time([[1, 2, 1]], 2, 1) == 1
    assert network_delay_time([[1, 2, 1]], 2, 2) == -1

    assert min_cost_connect_points([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]) == 20
    assert min_cost_connect_points([[3, 12], [-2, 5], [-4, 1]]) == 18

    fl = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
    assert find_cheapest_price(4, fl, 0, 3, 1) == 700
    fl2 = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
    assert find_cheapest_price(3, fl2, 0, 2, 1) == 200
    assert find_cheapest_price(3, fl2, 0, 2, 0) == 500
    print("Day 26 - all tests passed")
