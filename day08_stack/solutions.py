"""
================================================================
 DAY 08 - STACK
================================================================
PATTERN : Stack (Last In, First Out)
SIGNAL WORDS -> "matching brackets", "most recent", "undo",
                "evaluate expression", "get min in O(1)"
MEMORY TRICK:
    "Whenever the LATEST unfinished thing must be closed FIRST -> stack"
    Python: stack = []; stack.append(x); stack.pop(); stack[-1]
================================================================
"""


# ----------------------------------------------------------------
# PROBLEM 1 - Valid Parentheses  (LeetCode #20, Easy)
# ----------------------------------------------------------------
#   "()[]{}" -> True     "(]" -> False     "([)]" -> False
#
# STEP BY STEP:
#   1. pairs = {')':'(', ']':'[', '}':'{'}
#   2. Opening bracket -> push
#   3. Closing bracket -> stack must be non-empty AND top must be
#      the matching opener -> pop; otherwise False
#   4. At the end the stack must be EMPTY
#
# TIME O(n)   SPACE O(n)
# ----------------------------------------------------------------
def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)
    return not stack


# ----------------------------------------------------------------
# PROBLEM 2 - Min Stack  (LeetCode #155, Medium)
# ----------------------------------------------------------------
# push, pop, top, getMin all in O(1).
#
# KEY INSIGHT: store each value TOGETHER with the minimum at that
# moment: (val, min_so_far). Popping restores the old minimum
# automatically.
#
# TIME O(1) each   SPACE O(n)
# ----------------------------------------------------------------
class MinStack:
    def __init__(self):
        self.stack = []                 # (value, min_at_this_point)

    def push(self, val):
        cur_min = val if not self.stack else min(val, self.stack[-1][1])
        self.stack.append((val, cur_min))

    def pop(self):
        self.stack.pop()

    def top(self):
        return self.stack[-1][0]

    def get_min(self):
        return self.stack[-1][1]


# ----------------------------------------------------------------
# PROBLEM 3 - Evaluate Reverse Polish Notation  (LeetCode #150, Medium)
# ----------------------------------------------------------------
#   ["2","1","+","3","*"]  ->  (2 + 1) * 3 = 9
#
# STEP BY STEP:
#   1. Number -> push
#   2. Operator -> b = pop(), a = pop()   (ORDER MATTERS: a op b)
#      push the result
#   3. Answer = the single item left
#
# GOTCHA: division truncates toward ZERO -> use int(a / b), not a // b
#         (-7 // 2 = -4 but expected -3)
# TIME O(n)   SPACE O(n)
# ----------------------------------------------------------------
def eval_rpn(tokens):
    stack = []
    for tok in tokens:
        if tok in "+-*/" and len(tok) == 1:
            b = stack.pop()
            a = stack.pop()
            if tok == "+":
                stack.append(a + b)
            elif tok == "-":
                stack.append(a - b)
            elif tok == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))
        else:
            stack.append(int(tok))
    return stack[0]


if __name__ == "__main__":
    assert is_valid("()[]{}") is True
    assert is_valid("(]") is False
    assert is_valid("([)]") is False
    assert is_valid("{[]}") is True
    assert is_valid("(") is False

    ms = MinStack()
    ms.push(-2); ms.push(0); ms.push(-3)
    assert ms.get_min() == -3
    ms.pop()
    assert ms.top() == 0
    assert ms.get_min() == -2

    assert eval_rpn(["2", "1", "+", "3", "*"]) == 9
    assert eval_rpn(["4", "13", "5", "/", "+"]) == 6
    assert eval_rpn(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]) == 22
    print("Day 08 - all tests passed")
