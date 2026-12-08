# Composed by fm/pipeline. contract=qwen-v2_33_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_33_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_33_3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
from typing import List


def sort_third(l: List) -> List:
    """This function takes a list l and returns a list l' such that
    l' is identical to l in the indicies that are not divisible by three, while its values at the indicies that are
    divisible by three are equal to the values of the corresponding indicies of l, but sorted.

    pre: len(l) <= 4
    pre: isinstance(l, list)
    post: all(l2[i] == l[i] for i in range(len(l)) if i % 3 != 0)
    post: [l2[i] for i in range(len(l)) if i % 3 == 0] == sorted([l[i] for i in range(len(l)) if i % 3 == 0])
    post: len(__return__) == len(l)

    >>> sort_third([1, 2, 3])
    [1, 2, 3]
    >>> sort_third([5, 6, 3, 4, 8, 9, 2])
    [2, 6, 3, 4, 8, 9, 5]
    """
    l2 = list(l)
    third_indices = [i for i in range(len(l)) if i % 3 == 0]
    third_values = sorted([l[i] for i in third_indices])
    for idx, val in zip(third_indices, third_values):
        l2[idx] = val
    return l2