# Composed by fm/pipeline. contract=qwen-v2_37_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_37_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_37_2.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
from typing import List


def sort_even(l: List) -> List:
    """This function takes a list l and returns a list l' such that
    l' is identical to l in the odd indicies, while its values at the even indicies are equal
    to the values of the even indicies of l, but sorted.

    >>> sort_even([1, 2, 3])
    [1, 2, 3]
    >>> sort_even([5, 6, 3, 4])
    [3, 6, 5, 4]

    pre: len(l) <= 4
    pre: isinstance(l, list)
    post: isinstance(__return__, list)
    post: len(__return__) == len(l)
    post: all(__return__[i] == l[i] for i in range(1, len(l), 2))
    post: sorted(__return__[i] for i in range(0, len(l), 2)) == sorted(l[i] for i in range(0, len(l), 2))
    post: all(__return__[i] in l for i in range(len(l)))
    """
    # Extract values at even indices
    even_values = [l[i] for i in range(0, len(l), 2)]
    # Sort the even-indexed values
    sorted_even = sorted(even_values)
    # Build the result list
    result = l.copy()
    # Place sorted values back at even indices
    for idx, val in zip(range(0, len(l), 2), sorted_even):
        result[idx] = val
    return result
