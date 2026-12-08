# Composed by fm/pipeline. contract=deepseek-v2_43_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_43_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_43_1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
from typing import List


def pairs_sum_to_zero(l: List[int]) -> bool:
    """
    Return True if two distinct elements of l sum to zero, and False otherwise.

    pre: len(l) <= 4
    pre: isinstance(l, list) and all(isinstance(x, int) for x in l)
    post: isinstance(__return__, bool)
    post: __return__ == any(l[i] + l[j] == 0 for i in range(len(l)) for j in range(i + 1, len(l)))
    """
    seen: set[int] = set()
    for x in l:
        if -x in seen:
            return True
        seen.add(x)
    return False
