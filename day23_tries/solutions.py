"""
================================================================
 DAY 23 - TRIES (PREFIX TREES)
================================================================
PATTERN : Tree where each edge is a character
SIGNAL WORDS -> "prefix", "starts with", "autocomplete", "dictionary
                of words", "search many words in a grid"
MEMORY TRICK:
    "A trie node = a dict of children + an is_end flag.
     Walk char by char; create when inserting, fail when searching."
SHORT VERSION with plain dicts:
    root = {}
    node = root
    for ch in word: node = node.setdefault(ch, {})
    node["$"] = True        # end-of-word marker
================================================================
"""


# ----------------------------------------------------------------
# PROBLEM 1 - Implement Trie  (LeetCode #208, Medium)
# ----------------------------------------------------------------
# insert(word), search(word), startsWith(prefix)
#
# STEP BY STEP:
#   insert: for each ch, create child if missing, move down; mark end
#   _walk(s): follow chars; return the node or None if a char is missing
#   search: node exists AND node.is_end
#   starts_with: node exists
#
# TIME O(L) per op   SPACE O(total chars)
# ----------------------------------------------------------------
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def _walk(self, s):
        node = self.root
        for ch in s:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._walk(prefix) is not None


# ----------------------------------------------------------------
# PROBLEM 2 - Design Add and Search Words  (LeetCode #211, Medium)
# ----------------------------------------------------------------
# search() may contain '.' which matches ANY letter.
#   add bad, dad, mad; search("pad")->F, "bad"->T, ".ad"->T, "b.."->T
#
# KEY INSIGHT: normal trie, but on '.' try EVERY child (DFS).
#
# STEP BY STEP:
#   dfs(i, node):
#     i == len(word) -> node.is_end
#     ch == '.' -> any(dfs(i+1, child) for child in children)
#     else -> ch in children and dfs(i+1, children[ch])
#
# TIME O(L) normal, O(26^dots * L) worst   SPACE O(total chars)
# ----------------------------------------------------------------
class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def add_word(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True

    def search(self, word):
        def dfs(i, node):
            if i == len(word):
                return node.is_end
            ch = word[i]
            if ch == ".":
                return any(dfs(i + 1, child) for child in node.children.values())
            return ch in node.children and dfs(i + 1, node.children[ch])

        return dfs(0, self.root)


# ----------------------------------------------------------------
# PROBLEM 3 - Word Search II  (LeetCode #212, Hard)
# ----------------------------------------------------------------
# Find ALL dictionary words that appear in the grid.
#   board = [["o","a","a","n"],["e","t","a","e"],
#            ["i","h","k","r"],["i","f","l","v"]]
#   words = ["oath","pea","eat","rain"]  ->  ["eat","oath"]
#
# WHY A TRIE? Running Word Search (Day 22) per word repeats work.
# A trie lets ONE DFS check all words at once, and stop as soon as
# the current path is not a prefix of any word.
#
# STEP BY STEP:
#   1. Build a trie; store the full word at its end node ("$": word)
#   2. DFS from every cell, walking the trie alongside the grid
#   3. When a node has "$", record the word and delete "$"
#      (so it's not found twice)
#   4. PRUNE: if a trie node becomes empty, delete it from its parent
#
# TIME O(rows*cols*4^L) worst, much faster in practice
# ----------------------------------------------------------------
def find_words(board, words):
    root = {}
    for w in words:
        node = root
        for ch in w:
            node = node.setdefault(ch, {})
        node["$"] = w

    rows, cols = len(board), len(board[0])
    found = []

    def dfs(r, c, parent):
        ch = board[r][c]
        node = parent[ch]
        if "$" in node:
            found.append(node.pop("$"))
        board[r][c] = "#"
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in node:
                dfs(nr, nc, node)
        board[r][c] = ch
        if not node:                 # nothing left below -> prune
            parent.pop(ch)

    for r in range(rows):
        for c in range(cols):
            if board[r][c] in root:
                dfs(r, c, root)
    return found


if __name__ == "__main__":
    t = Trie()
    t.insert("apple")
    assert t.search("apple") is True
    assert t.search("app") is False
    assert t.starts_with("app") is True
    t.insert("app")
    assert t.search("app") is True

    wd = WordDictionary()
    for w in ["bad", "dad", "mad"]:
        wd.add_word(w)
    assert wd.search("pad") is False
    assert wd.search("bad") is True
    assert wd.search(".ad") is True
    assert wd.search("b..") is True

    board = [["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]]
    assert sorted(find_words(board, ["oath", "pea", "eat", "rain"])) == ["eat", "oath"]
    assert find_words([["a", "b"], ["c", "d"]], ["abcb"]) == []
    print("Day 23 - all tests passed")
