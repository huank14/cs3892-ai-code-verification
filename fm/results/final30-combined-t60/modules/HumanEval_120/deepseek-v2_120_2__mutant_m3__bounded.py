# Composed by fm/pipeline. contract=deepseek-v2_120_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_120_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_120/mutants/m3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(arr) <= 4
# --- contract helpers ---
from typing import List, Sequence
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/120 (Zoey): k largest values in descending order

def maximum(arr: Sequence[int], k: int) -> List[int]:
    """
    Return a sorted list of the k largest elements in arr.

    pre: len(arr) <= 4
    pre: len(arr) >= 1 and len(arr) <= 1000
    pre: all(isinstance(x, int) and -1000 <= x <= 1000 for x in arr)
    pre: isinstance(k, int) and 0 <= k <= len(arr)
    post: isinstance(__return__, list)
    post: len(__return__) == k
    post: __return__ == sorted(arr)[len(arr) - k:]
    """
    if k == 0:
        return []
    ans = sorted(arr, reverse=True)[:k]
    return ans
