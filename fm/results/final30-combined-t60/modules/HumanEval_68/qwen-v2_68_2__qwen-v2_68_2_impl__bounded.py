# Composed by fm/pipeline. contract=qwen-v2_68_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_68_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_68_2.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(arr) <= 4
# --- contract helpers ---
from typing import List, Union
# --- implementation ---
from typing import List, Union


def pluck(arr: List[int]) -> List[int]:
    """
    Pluck the node with the smallest even value from a tree branch represented as an array.

    Given an array representing a branch of a tree that has non-negative integer nodes,
    this function returns a list [smallest_even_value, its_index] where the value is the
    smallest even node value in the array, and the index is the smallest index at which
    that value occurs. If no even values exist or the array is empty, it returns [].

    pre: len(arr) <= 4
    pre: isinstance(arr, list) and all(isinstance(v, int) and not isinstance(v, bool) and v >= 0 for v in arr)
    post: isinstance(__return__, list)
    post: (len(arr) == 0 or not any(v % 2 == 0 for v in arr)) if __return__ == [] else False
    post: __return__ != [] if (len(arr) > 0 and any(v % 2 == 0 for v in arr)) else True
    post: (len(__return__) == 2 and isinstance(__return__[0], int) and isinstance(__return__[1], int) and __return__[0] % 2 == 0 and 0 <= __return__[1] < len(arr) and arr[__return__[1]] == __return__[0]) if __return__ != [] else True
    post: all(not (arr[i] % 2 == 0 and (arr[i] < __return__[0] or (arr[i] == __return__[0] and i < __return__[1]))) for i in range(len(arr))) if __return__ != [] else True
    """
    if not arr:
        return []
    
    min_val = None
    min_idx = None
    
    for i, val in enumerate(arr):
        if val % 2 == 0:
            if min_val is None or val < min_val:
                min_val = val
                min_idx = i
    
    if min_val is None:
        return []
    
    return [min_val, min_idx]