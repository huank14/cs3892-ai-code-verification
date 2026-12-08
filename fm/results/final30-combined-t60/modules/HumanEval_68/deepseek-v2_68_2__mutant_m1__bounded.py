# Composed by fm/pipeline. contract=deepseek-v2_68_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_68_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_68/mutants/m1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(arr) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m1 of HumanEval/68 (Zoey): ties resolved to the largest index

def pluck(arr: List[int]) -> List[int]:
    """
    Return [smallest even value, its first index] from arr, or [] if no even values.

    pre: len(arr) <= 4
    pre: isinstance(arr, list)
    pre: all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in arr)
    post: __return__ == ([] if not any(v % 2 == 0 for v in arr) else [min(v for v in arr if v % 2 == 0), min(i for i, v in enumerate(arr) if v == min(v for v in arr if v % 2 == 0))])
    """
    if(len(arr) == 0): return []
    evens = list(filter(lambda x: x%2 == 0, arr))
    if(evens == []): return []
    return [min(evens), len(arr) - 1 - arr[::-1].index(min(evens))]
