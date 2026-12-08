# Composed by fm/pipeline. contract=qwen-v2_120_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_120_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_120/mutants/m3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(arr) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/120 (Zoey): k largest values in descending order

def maximum(arr: List[int], k: int) -> List[int]:
    """
    Given an array arr of integers and a non-negative integer k (0 <= k <= len(arr)),
    return a sorted list of length k containing the k largest elements of arr.

    Examples:
        >>> maximum([-3, -4, 5], 3)
        [-4, -3, 5]
        >>> maximum([4, -4, 4], 2)
        [4, 4]
        >>> maximum([-3, 2, 1, 2, -1, -2, 1], 1)
        [2]

    pre: len(arr) <= 4
    pre:
        isinstance(arr, list) and all(isinstance(x, int) for x in arr) and isinstance(k, int) and 0 <= k <= len(arr)
    post:
        isinstance(__return__, list) and len(__return__) == k
    post:
        all(isinstance(x, int) for x in __return__)
    post:
        __return__ == sorted(__return__)
    post:
        (k == 0) or (sorted(arr, reverse=True)[:k] == sorted(__return__, reverse=True))
    """
    if k == 0:
        return []
    ans = sorted(arr, reverse=True)[:k]
    return ans
