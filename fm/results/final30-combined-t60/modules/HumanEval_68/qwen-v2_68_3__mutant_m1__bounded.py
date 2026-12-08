# Composed by fm/pipeline. contract=qwen-v2_68_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_68_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_68/mutants/m1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(arr) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m1 of HumanEval/68 (Zoey): ties resolved to the largest index

def pluck(arr: List[int]) -> List[int]:
    """
    Given an array representing a branch of a tree that has non-negative integer nodes,
    pluck the node with the smallest even value (breaking ties by smallest index).

    Args:
        arr: A list of non-negative integers.

    Returns:
        A list [smallest_even_value, its_index] where smallest_even_value is the smallest
        even number in arr and its_index is the smallest index at which that value occurs.
        Returns [] if there are no even values or if arr is empty.

    Contract:
        pre: len(arr) <= 4
        pre: all(isinstance(x, int) for x in arr) and all(x >= 0 for x in arr)
        pre: len(arr) <= 10000
        post: isinstance(__return__, list)
        post: (len(__return__) == 0) if (len(arr) == 0 or all(x % 2 != 0 for x in arr)) else (len(__return__) == 2)
        post: (True) if (len(arr) == 0 or all(x % 2 != 0 for x in arr)) else (__return__[0] == min(x for x in arr if x % 2 == 0))
        post: (True) if (len(arr) == 0 or all(x % 2 != 0 for x in arr)) else (__return__[1] == next(i for i, x in enumerate(arr) if x % 2 == 0 and x == min(v for v in arr if v % 2 == 0)))
        post: (True) if (len(arr) == 0 or all(x % 2 != 0 for x in arr)) else (__return__[0] % 2 == 0)
        post: (True) if (len(arr) == 0 or all(x % 2 != 0 for x in arr)) else (0 <= __return__[1] < len(arr))
        post: (True) if (len(arr) == 0 or all(x % 2 != 0 for x in arr)) else (arr[__return__[1]] == __return__[0])
    """
    if(len(arr) == 0): return []
    evens = list(filter(lambda x: x%2 == 0, arr))
    if(evens == []): return []
    return [min(evens), len(arr) - 1 - arr[::-1].index(min(evens))]
