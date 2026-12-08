# Composed by fm/pipeline. contract=deepseek-v2_90_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_90_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_90/mutants/m6.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(lst) <= 4
# --- contract helpers ---
from typing import List, Optional
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m6 of HumanEval/90 (Zoey): crashes when there is no second value

def next_smallest(lst: List[int]) -> Optional[int]:
    """
    Return the second smallest distinct integer in a list of integers.

    pre: len(lst) <= 4
    pre: isinstance(lst, list) and all(isinstance(x, int) for x in lst)
    post: __return__ == (None if len(set(lst)) < 2 else sorted(set(lst))[1])
    """
    if not lst:
        return None
    return min(x for x in lst if x != min(lst))
