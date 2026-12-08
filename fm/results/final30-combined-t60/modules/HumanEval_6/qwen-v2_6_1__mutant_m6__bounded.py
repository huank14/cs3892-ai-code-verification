# Composed by fm/pipeline. contract=qwen-v2_6_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_6_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_6/mutants/m6.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(paren_string) <= 4
# --- contract helpers ---
from typing import List
def _is_well_formed_group(s: str) -> bool:
    depth = 0
    for ch in s:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth < 0:
                return False
    return depth == 0
def _max_nesting(g: str) -> int:
    depth = 0
    max_depth = 0
    for ch in g:
        if ch == "(":
            depth += 1
            if depth > max_depth:
                max_depth = depth
        elif ch == ")":
            depth -= 1
    return max_depth
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m6 of HumanEval/6 (Zoey): updates the maximum before incrementing depth (peak off by one, -1)
from typing import List


def parse_nested_parens(paren_string: str) -> List[int]:
    """
    pre: len(paren_string) <= 4
    pre: isinstance(paren_string, str)
    pre: (len(paren_string) == 0) or (all(c in "()" or c == " " for c in paren_string) and (paren_string.strip() != "" or len(paren_string) == 0))
    pre: (paren_string == "") or (all(c in "()" for c in paren_string.replace(" ", "")) and all(len(p) > 0 for p in paren_string.split()))
    pre: (paren_string == "") or (all(p.count("(") == p.count(")") for p in paren_string.split()))
    pre: (paren_string == "") or (all(_is_well_formed_group(p) for p in paren_string.split()))
    post: isinstance(__return__, list)
    post: all(isinstance(x, int) for x in __return__)
    post: len(__return__) == (0 if paren_string == "" else len(paren_string.split()))
    post: (paren_string == "") or (all(__return__[i] == _max_nesting(paren_string.split()[i]) for i in range(len(__return__))))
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
