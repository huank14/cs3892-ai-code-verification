# Composed by fm/pipeline. contract=deepseek-v2_90_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_90_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_90/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(lst) <= 4
# --- contract helpers ---
from typing import List, Optional
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/90 (Zoey): single distinct value not handled (< 2 becomes < 1)

def next_smallest(lst: List[int]) -> Optional[int]:
    """
    Return the second smallest distinct integer in lst, or None if it does not exist.

    pre: len(lst) <= 4
    pre: isinstance(lst, list)
    pre: all(isinstance(x, int) for x in lst)
    post: (__return__ is None) == (len(set(lst)) < 2)
    post: __return__ is None or __return__ in lst
    post: __return__ is None or len({x for x in lst if x < __return__}) == 1
    """
    lst = sorted(set(lst))
    return None if len(lst) < 1 else lst[1]
