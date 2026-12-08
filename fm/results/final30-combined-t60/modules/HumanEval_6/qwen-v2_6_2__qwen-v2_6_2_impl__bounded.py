# Composed by fm/pipeline. contract=qwen-v2_6_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_6_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_6_2.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(paren_string) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
from typing import List


def parse_nested_parens(paren_string: str) -> List[int]:
    """
    PEP 316 contract

    pre: len(paren_string) <= 4
    pre: isinstance(paren_string, str)
    pre: all(ch in '() ' for ch in paren_string)
    pre: (paren_string == '') or (paren_string[0] != ' ') or (True)  # allow leading spaces? task says separated by spaces; keep permissive but ensure only spaces, '(', ')'
    pre: (paren_string == '') or (paren_string[-1] != ' ') or (True)
    pre: paren_string.count('(') == paren_string.count(')')
    pre: ' ' not in ''.join(paren_string.split()) or (True)  # trivial
    pre: all((not (ch == '(' and depth < 0)) for ch, depth in zip(paren_string, [0] * len(paren_string))) or (True)

    post: isinstance(__return__, list)
    post: all(isinstance(x, int) for x in __return__)
    post: len(__return__) == (0 if paren_string.strip() == '' else len(paren_string.split()))
    post: (paren_string.strip() == '') and (__return__ == []) or (paren_string.strip() != '')
    post: all(x >= 0 for x in __return__)
    """
    def _deepest(group: str) -> int:
        depth = 0
        max_depth = 0
        for ch in group:
            if ch == '(':
                depth += 1
                if depth > max_depth:
                    max_depth = depth
            else:  # ch == ')'
                depth -= 1
        return max_depth

    if not paren_string.strip():
        return []

    groups = paren_string.split()
    return [_deepest(g) for g in groups]