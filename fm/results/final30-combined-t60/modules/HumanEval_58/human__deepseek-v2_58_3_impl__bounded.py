# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_58/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_58_3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l1) <= 3 and len(l2) <= 3
# --- contract helpers ---
def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)
def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)
# --- implementation ---
from typing import Any


def _contains(seq: list, value: Any) -> bool:
    """Return True if seq contains value using equality."""
    return any(item == value for item in seq)


def _unique(seq: list) -> list:
    """Return elements from seq with duplicates removed, preserving first occurrence."""
    result = []
    for item in seq:
        if not _contains(result, item):
            result.append(item)
    return result


def common(l1: list[int], l2: list[int]) -> list[int]:
    """Return each common value once, in increasing order.

    pre: len(l1) <= 3 and len(l2) <= 3
    pre: isinstance(l1, list) and isinstance(l2, list) and all((_spec_int(x) for x in l1 + l2))
    post: _spec_int_list(__return__) and set(__return__) == set(__old__.l1).intersection(__old__.l2) and all(a < b for a, b in zip(__return__, __return__[1:]))
    """
    return sorted(_unique([x for x in l1 if _contains(l2, x)]))
