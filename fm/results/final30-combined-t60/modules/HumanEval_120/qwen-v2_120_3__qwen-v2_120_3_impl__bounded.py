# Composed by fm/pipeline. contract=qwen-v2_120_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_120_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_120_3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(arr) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
from typing import List


def maximum(arr: List[int], k: int) -> List[int]:
    """
    Given an array arr of integers and a positive integer k, return a sorted list
    of length k with the maximum k numbers in arr.

    Example 1:

        Input: arr = [-3, -4, 5], k = 3
        Output: [-4, -3, 5]

    Example 2:

        Input: arr = [4, -4, 4], k = 2
        Output: [4, 4]

    Example 3:

        Input: arr = [-3, 2, 1, 2, -1, -2, 1], k = 1
        Output: [2]

    Note:
        1. The length of the array will be in the range of [1, 1000].
        2. The elements in the array will be in the range of [-1000, 1000].
        3. 0 <= k <= len(arr)

    pre: len(arr) <= 4
    pre: len(arr) >= 1
    pre: all(isinstance(x, int) for x in arr)
    pre: isinstance(k, int)
    pre: 0 <= k <= len(arr)
    post: len(__return__) == k
    post: __return__ == sorted(__return__)
    post: (k == 0) or (all(x in arr for x in __return__) and sum(1 for x in __return__ if arr.count(x) > 0) == k)
    post: (k == 0) or (all(x in arr for x in __return__))
    post: (k == 0) or (sorted(__return__) == sorted(sorted(arr, reverse=True)[:k], reverse=False))
    """
    if k == 0:
        return []
    # Sort the array in descending order and take the top k elements
    sorted_desc = sorted(arr, reverse=True)
    top_k = sorted_desc[:k]
    # Return them in sorted (ascending) order
    return sorted(top_k)
