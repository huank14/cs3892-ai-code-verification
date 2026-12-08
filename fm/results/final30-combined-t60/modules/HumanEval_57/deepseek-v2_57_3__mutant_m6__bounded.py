# Composed by fm/pipeline. contract=deepseek-v2_57_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_57_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_57/mutants/m6.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import Any
def _comparable(a: Any, b: Any) -> bool:
    try:
        a <= b
        a >= b
    except TypeError:
        return False
    return True
def _non_decreasing(l: list) -> bool:
    return all(l[i] <= l[i + 1] for i in range(len(l) - 1))
def _non_increasing(l: list) -> bool:
    return all(l[i] >= l[i + 1] for i in range(len(l) - 1))
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m6 of HumanEval/57 (Zoey): duplicates removed before comparing (ties rejected)


def monotonic(l: list) -> bool:
    """Return True if list elements are monotonically increasing or decreasing.

    pre: len(l) <= 4
    pre: isinstance(l, list)
    pre: all(_comparable(l[i], l[i + 1]) for i in range(len(l) - 1))
    post: type(__return__) is bool
    post: __return__ == (_non_decreasing(l) or _non_increasing(l))

    >>> monotonic([1, 2, 4, 20])
    True
    >>> monotonic([1, 20, 4, 10])
    False
    >>> monotonic([4, 1, 0, -10])
    True
    """
    if l == sorted(set(l)) or l == sorted(set(l), reverse=True):
        return True
    return False
