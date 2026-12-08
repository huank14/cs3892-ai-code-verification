# Composed by fm/pipeline. contract=deepseek-v2_37_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_37_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_37_3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import Any, List
# --- implementation ---
from typing import Any, List


def sort_even(l: List[Any]) -> List[Any]:
    """Return a copy of l with the values at even indices sorted ascending.

    pre: len(l) <= 4
    pre: isinstance(l, list)
    post: isinstance(__return__, list)
    post: len(__return__) == len(l)
    post: all(__return__[i] == l[i] for i in range(1, len(l), 2))
    post: __return__[::2] == sorted(l[::2])
    """
    result = list(l)
    result[::2] = sorted(l[::2])
    return result
