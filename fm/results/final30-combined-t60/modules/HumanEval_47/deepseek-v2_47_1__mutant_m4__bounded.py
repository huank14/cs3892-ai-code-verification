# Composed by fm/pipeline. contract=deepseek-v2_47_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_47_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_47/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import List, Union
Number = Union[int, float]
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/47 (Zoey): odd length takes the element left of the middle


def median(l: List[Number]) -> Number:
    """Return median of elements in the list l.

    >>> median([3, 1, 2, 4, 5])
    3
    >>> median([-10, 4, 6, 1000, 10, 20])
    15.0

    pre: len(l) <= 4
    pre: len(l) > 0
    pre: all(isinstance(x, (int, float)) for x in l)
    post: (__return__ == sorted(l)[len(l) // 2]) if len(l) % 2 == 1 else (__return__ == (sorted(l)[len(l) // 2 - 1] + sorted(l)[len(l) // 2]) / 2)
    """
    l = sorted(l)
    if len(l) % 2 == 1:
        return l[len(l) // 2 - 1]
    else:
        return (l[len(l) // 2 - 1] + l[len(l) // 2]) / 2.0
