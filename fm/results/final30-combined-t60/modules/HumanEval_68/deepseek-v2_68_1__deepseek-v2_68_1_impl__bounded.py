# Composed by fm/pipeline. contract=deepseek-v2_68_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_68_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_68_1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(arr) <= 4
# --- contract helpers ---
from typing import List, Optional
# --- implementation ---
from typing import List, Optional


def pluck(arr: List[int]) -> List[int]:
    """
    Return the smallest even value and its first index, or [] if none exists.

    pre: len(arr) <= 4
    pre: isinstance(arr, list) and all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in arr)
    post: (not any(x % 2 == 0 for x in arr)) == (__return__ == [])
    post: (any(x % 2 == 0 for x in arr)) == (isinstance(__return__, list) and len(__return__) == 2 and isinstance(__return__[0], int) and isinstance(__return__[1], int) and __return__[0] % 2 == 0 and __return__[0] in arr and __return__[1] == arr.index(__return__[0]) and all(x % 2 != 0 or x >= __return__[0] for x in arr))
    """
    smallest_even: Optional[int] = None
    smallest_index: int = -1

    for index, value in enumerate(arr):
        if value % 2 == 0 and (smallest_even is None or value < smallest_even):
            smallest_even = value
            smallest_index = index

    if smallest_even is None:
        return []

    return [smallest_even, smallest_index]
