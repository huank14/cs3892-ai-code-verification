# Composed by fm/pipeline. contract=qwen-v2_47_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_47_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_47/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import List, Union
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/47 (Zoey): odd length takes the element left of the middle


def median(l: List[Union[int, float]]) -> Union[int, float]:
    """Return the median of elements in the list l.

    The median is defined as:
    - If the list has an odd number of elements, the middle element after sorting.
    - If the list has an even number of elements, the average (float) of the two middle elements after sorting.

    pre: len(l) <= 4
    pre:
        len(l) > 0
        all(isinstance(x, (int, float)) for x in l)
        all(not (isinstance(x, float) and (x != x or x == float('inf') or x == float('-inf'))) for x in l)
    post:
        (len(l) % 2 == 1) and (__return__ == sorted(l)[len(l) // 2])
        (len(l) % 2 == 0) and (__return__ == (sorted(l)[len(l) // 2 - 1] + sorted(l)[len(l) // 2]) / 2)
    """
    l = sorted(l)
    if len(l) % 2 == 1:
        return l[len(l) // 2 - 1]
    else:
        return (l[len(l) // 2 - 1] + l[len(l) // 2]) / 2.0
