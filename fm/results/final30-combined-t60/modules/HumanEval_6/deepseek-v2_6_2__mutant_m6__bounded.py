# Composed by fm/pipeline. contract=deepseek-v2_6_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_6_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_6/mutants/m6.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(paren_string) <= 4
# --- contract helpers ---
from typing import List
def _is_balanced(group: str) -> bool:
    """Return True if group is a balanced parentheses sequence."""
    depth = 0
    for ch in group:
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
            if depth < 0:
                return False
    return depth == 0
def _max_nesting_depth(group: str) -> int:
    """Return the maximum nesting depth of a balanced parentheses group."""
    depth = 0
    maximum = 0
    for ch in group:
        if ch == '(':
            depth += 1
            if depth > maximum:
                maximum = depth
        elif ch == ')':
            depth -= 1
    return maximum
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m6 of HumanEval/6 (Zoey): updates the maximum before incrementing depth (peak off by one, -1)
from typing import List


def parse_nested_parens(paren_string: str) -> List[int]:
    """Return the deepest nesting level for each space-separated parentheses group.

    >>> parse_nested_parens('(()()) ((())) () ((())()())')
    [2, 3, 1, 3]

    pre: len(paren_string) <= 4
    pre: isinstance(paren_string, str)
    pre: all(ch in '() ' for ch in paren_string)
    pre: all(_is_balanced(group) for group in paren_string.split())
    post: isinstance(__return__, list)
    post: all(isinstance(x, int) and x >= 0 for x in __return__)
    post: __return__ == [_max_nesting_depth(group) for group in paren_string.split()]
    """
    def parse_paren_group(s):
        depth = 0
        max_depth = 0
        for c in s:
            if c == '(':
                max_depth = max(depth, max_depth)
                depth += 1
            else:
                depth -= 1

        return max_depth

    return [parse_paren_group(x) for x in paren_string.split(' ') if x]
