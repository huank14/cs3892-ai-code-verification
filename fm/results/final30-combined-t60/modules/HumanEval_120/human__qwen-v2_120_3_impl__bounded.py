# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_120/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_120_3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(arr) <= 4
# --- contract helpers ---
def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)
def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)
# --- implementation ---
from typing import List


def maximum(arr: list[int], k: int) -> list[int]:
    """Return the largest k original values in ascending order.

    pre: len(arr) <= 4
    pre: isinstance(arr, list) and 1 <= len(arr) <= 1000 and all((_spec_int(x) and -1000 <= x <= 1000 for x in arr)) and _spec_int(k) and (0 <= k <= len(arr))
    post: _spec_int_list(__return__) and __return__ == sorted(__old__.arr)[len(__old__.arr) - k:]
    """
    if k == 0:
        return []
    # Sort the array in descending order and take the top k elements
    sorted_desc = sorted(arr, reverse=True)
    top_k = sorted_desc[:k]
    # Return them in sorted (ascending) order
    return sorted(top_k)
