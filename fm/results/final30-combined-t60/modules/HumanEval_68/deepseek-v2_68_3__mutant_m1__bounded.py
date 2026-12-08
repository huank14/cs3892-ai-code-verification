# Composed by fm/pipeline. contract=deepseek-v2_68_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_68_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_68/mutants/m1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(arr) <= 4
# --- contract helpers ---
from typing import List
def _expected_pluck(arr: List[int]) -> List[int]:
    evens = [(value, index) for index, value in enumerate(arr) if value % 2 == 0]
    if not evens:
        return []
    smallest_even = min(value for value, _ in evens)
    for index, value in enumerate(arr):
        if value == smallest_even:
            return [smallest_even, index]
    return []
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m1 of HumanEval/68 (Zoey): ties resolved to the largest index

def pluck(arr: List[int]) -> List[int]:
    """
    Given an array of non-negative integers, return the smallest even value and its smallest index.
    If there are no even values or the array is empty, return [].

    pre: len(arr) <= 4
    pre: isinstance(arr, list) and all(isinstance(x, int) and x >= 0 for x in arr)
    post: isinstance(__return__, list)
    post: __return__ == _expected_pluck(arr)
    """
    if(len(arr) == 0): return []
    evens = list(filter(lambda x: x%2 == 0, arr))
    if(evens == []): return []
    return [min(evens), len(arr) - 1 - arr[::-1].index(min(evens))]
