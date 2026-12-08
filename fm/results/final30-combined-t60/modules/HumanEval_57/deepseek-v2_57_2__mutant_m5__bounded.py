# Composed by fm/pipeline. contract=deepseek-v2_57_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_57_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_57/mutants/m5.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import Any
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/57 (Zoey): last element ignored


def monotonic(l: list[Any]) -> bool:
    """Return True if list elements are monotonically increasing or decreasing.

    pre: len(l) <= 4
    pre: isinstance(l, list)
    post: __return__ is True or __return__ is False
    post: __return__ == (all(l[i] <= l[i + 1] for i in range(len(l) - 1)) or all(l[i] >= l[i + 1] for i in range(len(l) - 1)))

    >>> monotonic([1, 2, 4, 20])
    True
    >>> monotonic([1, 20, 4, 10])
    False
    >>> monotonic([4, 1, 0, -10])
    True
    >>> monotonic([])
    True
    >>> monotonic([1, 1, 2, 2])
    True
    """
    if l[:-1] == sorted(l[:-1]) or l[:-1] == sorted(l[:-1], reverse=True):
        return True
    return False
