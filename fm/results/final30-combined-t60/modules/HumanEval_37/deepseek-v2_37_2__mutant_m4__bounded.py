# Composed by fm/pipeline. contract=deepseek-v2_37_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_37_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_37/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import Any, List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/37 (Zoey): smallest even-index value appended at the end instead of the largest


def sort_even(l: List[Any]) -> List[Any]:
    """Return a copy of ``l`` with the values at even indices sorted.

    >>> sort_even([1, 2, 3])
    [1, 2, 3]
    >>> sort_even([5, 6, 3, 4])
    [3, 6, 5, 4]

    pre: len(l) <= 4
    pre: isinstance(l, list)
    post: isinstance(__return__, list)
    post: len(__return__) == len(l)
    post: __return__[1::2] == l[1::2]
    post: __return__[::2] == sorted(l[::2])
    """
    evens = l[::2]
    odds = l[1::2]
    evens.sort()
    ans = []
    for e, o in zip(evens, odds):
        ans.extend([e, o])
    if len(evens) > len(odds):
        ans.append(evens[0])
    return ans
