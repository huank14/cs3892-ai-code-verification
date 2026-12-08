# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_37/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_37_3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)
def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)
# --- implementation ---
from typing import Any


def sort_even(l: list[int]) -> list[int]:
    """Sort the even-indexed values and retain every odd-indexed value.

    pre: len(l) <= 4
    pre: isinstance(l, list) and all((_spec_int(x) for x in l))
    post: _spec_int_list(__return__) and __return__[::2] == sorted(__old__.l[::2]) and __return__[1::2] == __old__.l[1::2]
    """
    even_vals = [l[i] for i in range(0, len(l), 2)]
    even_sorted = sorted(even_vals)
    result = l[:]
    idx = 0
    for i in range(0, len(result), 2):
        result[i] = even_sorted[idx]
        idx += 1
    return result
