# Composed by fm/pipeline. contract=deepseek-v2_6_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_6_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_6/mutants/m6.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(paren_string) <= 4
# --- contract helpers ---
from typing import List
def _is_balanced_group(group: str) -> bool:
    depth = 0
    for ch in group:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth < 0:
                return False
        else:
            return False
    return depth == 0
def _max_nesting_depth(group: str) -> int:
    depth = 0
    max_depth = 0
    for ch in group:
        if ch == "(":
            depth += 1
            if depth > max_depth:
                max_depth = depth
        else:
            depth -= 1
    return max_depth
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m6 of HumanEval/6 (Zoey): updates the maximum before incrementing depth (peak off by one, -1)
from typing import List


def parse_nested_parens(paren_string: str) -> List[int]:
    """Return the deepest nesting level for each space-separated parenthesis group.

    >>> parse_nested_parens('(()()) ((())) () ((())()())')
    [2, 3, 1, 3]

    pre: len(paren_string) <= 4
    pre: isinstance(paren_string, str)
    pre: all(c in "() " for c in paren_string)
    pre: all(_is_balanced_group(g) for g in paren_string.split())
    post: isinstance(__return__, list)
    post: all(isinstance(x, int) for x in __return__)
    post: len(__return__) == len(paren_string.split())
    post: __return__ == [_max_nesting_depth(g) for g in paren_string.split()]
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
