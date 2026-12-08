# Composed by fm/pipeline. contract=qwen-v2_90_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_90_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_90/mutants/m4.py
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
    Return the second smallest distinct element of the list, or None if there are fewer than two distinct elements.

    pre: len(lst) <= 4
    pre: isinstance(lst, list) and all(isinstance(x, int) for x in lst)
    post: __return__ is None or (isinstance(__return__, int) and __return__ in set(lst))
    post: __return__ is None or (len(set(lst)) >= 2 and __return__ == min(sorted(set(lst))[1:]))
    post: __return__ is None or (__return__ != min(lst))
    post: __return__ is None or (all(x >= __return__ for x in set(lst)) and sum(1 for x in set(lst) if x < __return__) == 1)
    post: (len(set(lst)) < 2) == (__return__ is None)
    post: __return__ is not None or len(lst) < 2
    post: __return__ is not None or (len(lst) >= 2 and len(set(lst)) < 2)
    post: __return__ is not None or (len(lst) == 0 or len(set(lst)) == 1)
    """
    lst = sorted(set(lst))
    return None if len(lst) < 1 else lst[1]
