# Composed by fm/pipeline. contract=qwen-v2_37_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_37_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_37/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import Any
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/37 (Zoey): smallest even-index value appended at the end instead of the largest


def sort_even(l: list) -> list:
    """This function takes a list l and returns a list l' such that
    l' is identical to l in the odd indices, while its values at the even indices are equal
    to the values of the even indices of l, but sorted.

    pre: len(l) <= 4
    pre: isinstance(l, list)
    post: isinstance(__return__, list)
    post: len(__return__) == len(l)
    post: all(__return__[i] == l[i] for i in range(1, len(l), 2))
    post: [__return__[i] for i in range(0, len(l), 2)] == sorted(l[i] for i in range(0, len(l), 2))
    post: [__return__[i] for i in range(0, len(l), 2)] == sorted(l[i] for i in range(0, len(l), 2))

    >>> sort_even([1, 2, 3])
    [1, 2, 3]
    >>> sort_even([5, 6, 3, 4])
    [3, 6, 5, 4]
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
