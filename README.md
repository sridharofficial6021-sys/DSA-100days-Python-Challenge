# 30 Days of Coding Interview Patterns (Python)

90 of the most-asked interview problems, grouped by the **pattern** that solves them.
Every problem has the question and an example, the key idea, a **step-by-step** solution with a dry run, a **memory trick**, clean Python code, time/space complexity and tests you can run.

> The real skill is not memorising 90 answers. It is spotting the **pattern** in under 2 minutes, then applying a template you know by heart.

---

## How to use this repo every day (about 2 hours)

| Time | What to do |
|---|---|
| 10 min | Read the day's header: the **pattern**, its **signal words** and the **memory trick** |
| 20 min per problem | Read the problem statement **only**. Close the file. Solve it yourself in `my_solutions/dayXX.py` |
| 10 min per problem | Stuck? Read the "KEY INSIGHT" only, then try again. Then compare with the full solution |
| 10 min | Run the tests: `python dayXX_.../solutions.py` |
| 5 min | Commit and push (commands below) |
| Next morning, 10 min | Re-solve **yesterday's** hardest problem from a blank file (spaced repetition) |

**Days 7, 14, 21 and 28 are revision checkpoints.** Re-solve the whole previous week from memory before starting the new topic.

---

## Push to GitHub every day

**One-time setup**
```bash
# 1. Create an empty repo on github.com, e.g. "dsa-30-days" (no README)
# 2. In this folder:
git init
git add .
git commit -m "Day 00: setup 30-day DSA plan"
git branch -M main
git remote add origin https://github.com/<your-username>/dsa-30-days.git
git push -u origin main
```

**Every day**
```bash
python run_all.py                     # make sure everything passes
git add .
git commit -m "Day 05: Two Pointers - Container With Most Water, Trapping Rain Water, Move Zeroes"
git push
```

Tip: commit **your own** solutions in `my_solutions/`. Recruiters can tell copied code from 30 days of honest, growing work, and a green contribution graph backs it up.

---

## The 30-day plan

| Day | Pattern | Problems (LeetCode #) |
|---|---|---|
| 01 | Hash Map / Set | Two Sum (1), Contains Duplicate (217), Valid Anagram (242) |
| 02 | Hash key, Bucket sort, Prefix x Suffix | Group Anagrams (49), Top K Frequent (347), Product Except Self (238) |
| 03 | Set "start of run", Prefix sum + map | Longest Consecutive (128), Subarray Sum = K (560), Valid Sudoku (36) |
| 04 | Two Pointers (opposite ends) | Valid Palindrome (125), Two Sum II (167), 3Sum (15) |
| 05 | Two Pointers (greedy, read/write) | Container With Most Water (11), Trapping Rain Water (42), Move Zeroes (283) |
| 06 | Sliding Window (variable) | Best Time to Buy/Sell (121), Longest Substring No Repeat (3), Char Replacement (424) |
| 07 | Sliding Window + Deque | Minimum Window Substring (76), Permutation in String (567), Sliding Window Max (239) |
| 08 | Stack | Valid Parentheses (20), Min Stack (155), Evaluate RPN (150) |
| 09 | Monotonic Stack | Daily Temperatures (739), Next Greater Element (496), Largest Rectangle (84) |
| 10 | Binary Search | Binary Search (704), Search Rotated Array (33), Min in Rotated Array (153) |
| 11 | Binary Search on Answer | Koko Eating Bananas (875), Ship Packages in D Days (1011), Search 2D Matrix (74) |
| 12 | Linked List basics, Fast/Slow | Reverse List (206), Merge Two Lists (21), Linked List Cycle (141) |
| 13 | Linked List + Design | Remove Nth From End (19), Reorder List (143), **LRU Cache (146)** |
| 14 | Heap merge, Floyd (revision day) | Merge K Lists (23), Add Two Numbers (2), Find Duplicate (287) |
| 15 | Tree DFS | Max Depth (104), Invert Tree (226), Diameter (543) |
| 16 | Tree BFS, BST property | Level Order (102), Right Side View (199), LCA of BST (235) |
| 17 | BST, Inorder, Build tree | Validate BST (98), Kth Smallest (230), Build from Pre+Inorder (105) |
| 18 | Hard trees, Serialization | Max Path Sum (124), Serialize/Deserialize (297), Subtree (572) |
| 19 | Heap / Priority Queue | Kth Largest in Stream (703), K Closest Points (973), Median of Stream (295) |
| 20 | Intervals | Merge Intervals (56), Insert Interval (57), Meeting Rooms II (253) |
| 21 | Backtracking | Subsets (78), Permutations (46), Combination Sum (39) |
| 22 | Backtracking on grids/constraints | Word Search (79), Letter Combinations (17), N-Queens (51) |
| 23 | Trie | Implement Trie (208), Add & Search Words (211), Word Search II (212) |
| 24 | Graph DFS/BFS | Number of Islands (200), Clone Graph (133), Rotting Oranges (994) |
| 25 | Topo sort, Union-Find, BFS | Course Schedule I/II (207/210), Redundant Connection (684), Word Ladder (127) |
| 26 | Dijkstra, Prim, Bellman-Ford | Network Delay (743), Min Cost Connect Points (1584), Cheapest Flights K Stops (787) |
| 27 | 1D DP | Climbing Stairs (70), House Robber (198), Coin Change (322) |
| 28 | 1D DP + 0/1 Knapsack | LIS (300), Word Break (139), Partition Equal Subset Sum (416) |
| 29 | 2D DP | Unique Paths (62), LCS (1143), Edit Distance (72) |
| 30 | Greedy + Bits | Max Subarray (53), Jump Game (55), Single Number (136) + bit tricks |

---

## The 6-step method for ANY interview problem

Remember it as **"C-B-O-C-T-C"**: *Clarify, Brute, Optimise, Code, Test, Complexity*.

1. **Clarify** (2 min). Repeat the problem back. Ask: Can the input be empty? Negative numbers? Duplicates? Is it sorted? How big is n?
2. **Brute force** (2 min). Say the simplest solution and its complexity out loud. That shows you can always produce *something*.
3. **Optimise**. Match the signal words to a pattern (table below). Ask: *"What work am I repeating? What can I remember?"*
4. **Code**. Clean names, small helper functions. Talk while you type.
5. **Test**. Dry-run one normal example, then the edge cases (empty input, one element, all the same, negatives).
6. **Complexity**. State time and space, and why.

---

## Pattern recognition table (read this before every interview)

| If the problem says... | Think... |
|---|---|
| "pair / sum / seen before / count / duplicate" | **Hash map / set** |
| "sorted array" + pair/triplet | **Two pointers** |
| "longest/shortest **substring/subarray**", "contiguous" | **Sliding window** |
| "subarray sum = k" with negatives | **Prefix sum + hash map** |
| "next greater/smaller", "days until warmer" | **Monotonic stack** |
| "matching brackets", "undo", "evaluate expression" | **Stack** |
| "sorted" / "rotated" / "O(log n)" | **Binary search** |
| "minimum capacity/speed/time such that..." | **Binary search on the answer** |
| "cycle", "middle", "nth from end" in a list | **Fast & slow pointers** |
| "top k", "kth largest", "k closest", "median stream" | **Heap** |
| "overlapping", "meetings", "merge ranges" | **Sort by start + sweep** |
| "all subsets / permutations / combinations" | **Backtracking** |
| "prefix", "dictionary of words", "autocomplete" | **Trie** |
| "islands", "regions", "connected cells" | **Grid DFS/BFS** |
| "shortest steps" (unweighted) | **BFS** |
| "prerequisites", "order of tasks" | **Topological sort** |
| "already connected?", "redundant edge", "components" | **Union-Find** |
| "cheapest / shortest path with weights" | **Dijkstra** |
| "number of ways", "min/max cost", "can you reach" | **Dynamic programming** |
| "two strings", "edit", "common subsequence" | **2D DP** |
| "appears once, others twice", "no extra space" | **XOR / bits** |
| "maximum subarray sum" | **Kadane** |

## Complexity from constraints (a quick hint for what's expected)

| n up to | Target complexity |
|---|---|
| 10-12 | O(n!) / O(2^n): backtracking |
| 20-25 | O(2^n): subsets, bitmask |
| 500 | O(n^3) |
| 5,000 | O(n^2) |
| 100,000 - 1,000,000 | O(n log n) or O(n) |
| bigger | O(log n) or O(1): binary search, math |

---

## Files
- `dayXX_<topic>/solutions.py`: 3 problems per day with explanations and tests
- `PATTERNS_CHEATSHEET.md`: every code template on one page (revise it the night before an interview)
- `run_all.py`: runs every day's tests
- `my_solutions/`: **your** daily attempts (this is what you push)

## After the 30 days
- Do a second pass: solve all 90 again **without** looking, timed at 25 minutes each.
- Then do 2 new problems a day on LeetCode, tagged with the pattern you're weakest at.
- Practise speaking: explain one solution out loud to a friend or a recording every day.
