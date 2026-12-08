# Composed by fm/pipeline. contract=deepseek-v2_33_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_33_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_33/mutants/m1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import Any, List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m1 of HumanEval/33 (Zoey): third-index values sorted in descending order


def sort_third(l: List[Any]) -> List[Any]:
    """Return a copy of ``l`` with the values at indices divisible by 3 sorted.

    The returned list keeps all values at indices not divisible by 3 in their
    original positions. Values at indices 0, 3, 6, ... are replaced by the
    sorted version of the original values at those same indices.

    pre: len(l) <= 4
    pre: isinstance(l, list)
    post: isinstance(__return__, list)
    post: len(__return__) == len(l)
    post: __return__[::3] == sorted(l[::3])
    post: __return__[1::3] == l[1::3]
    post: __return__[2::3] == l[2::3]

    >>> sort_third([1, 2, 3])
    [1, 2, 3]
    >>> sort_third([5, 6, 3, 4, 8, 9, 2])
    [2, 6, 3, 4, 8, 9, 5]
    """
    l = list(l)
    l[::3] = sorted(l[::3], reverse=True)
    return l
