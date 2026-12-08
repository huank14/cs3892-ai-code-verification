# Composed by fm/pipeline. contract=deepseek-v2_43_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_43_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_43/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/43 (Zoey): looks for equal values instead of opposite values


def pairs_sum_to_zero(l: List[int]) -> bool:
    """
    Return True if there are two distinct elements in the list that sum to zero,
    and False otherwise.

    >>> pairs_sum_to_zero([1, 3, 5, 0])
    False
    >>> pairs_sum_to_zero([1, 3, -2, 1])
    False
    >>> pairs_sum_to_zero([1, 2, 3, 7])
    False
    >>> pairs_sum_to_zero([2, 4, -5, 3, 5, 7])
    True
    >>> pairs_sum_to_zero([1])
    False

    pre: len(l) <= 4
    pre: isinstance(l, list) and all(isinstance(x, int) for x in l)
    post: isinstance(__return__, bool)
    post: __return__ == any(l[i] + l[j] == 0 for i in range(len(l)) for j in range(i + 1, len(l)))
    """
    for i, l1 in enumerate(l):
        for j in range(i + 1, len(l)):
            if l1 == l[j]:
                return True
    return False
