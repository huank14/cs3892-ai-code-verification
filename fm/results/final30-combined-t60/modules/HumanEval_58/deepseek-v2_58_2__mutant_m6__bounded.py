# Composed by fm/pipeline. contract=deepseek-v2_58_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_58_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_58/mutants/m6.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l1) <= 3 and len(l2) <= 3
# --- contract helpers ---
from typing import Any, List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m6 of HumanEval/58 (Zoey): sorted in descending order


def common(l1: List[Any], l2: List[Any]) -> List[Any]:
    """Return sorted unique common elements for two lists.

    >>> common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121])
    [1, 5, 653]
    >>> common([5, 3, 2, 8], [3, 2])
    [2, 3]

    pre: len(l1) <= 3 and len(l2) <= 3
    pre: isinstance(l1, list) and isinstance(l2, list)
    post: isinstance(__return__, list)
    post: all((x in __return__) == (x in l1 and x in l2) for x in __return__ + l1 + l2)
    post: all(__return__.count(x) == 1 for x in __return__)
    post: __return__ == sorted(__return__)
    """
    ret = set()
    for e1 in l1:
        for e2 in l2:
            if e1 == e2:
                ret.add(e1)
    return sorted(list(ret), reverse=True)
