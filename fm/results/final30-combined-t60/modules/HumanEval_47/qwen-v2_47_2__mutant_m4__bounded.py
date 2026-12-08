# Composed by fm/pipeline. contract=qwen-v2_47_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_47_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_47/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import Any
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/47 (Zoey): odd length takes the element left of the middle


def median(l: list) -> Any:
    """Return median of elements in the list l.

    pre: len(l) <= 4
    pre: len(l) > 0
    pre: all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in l)
    post: isinstance(__return__, (int, float))
    post: (len(l) % 2 == 1) and (len(l) == 1) and (__return__ == l[0])
    post: (len(l) % 2 == 1) and (len(l) > 1) and (__return__ == sorted(l)[len(l) // 2])
    post: (len(l) % 2 == 0) and (__return__ == (sorted(l)[len(l) // 2 - 1] + sorted(l)[len(l) // 2]) / 2.0)
    """
    l = sorted(l)
    if len(l) % 2 == 1:
        return l[len(l) // 2 - 1]
    else:
        return (l[len(l) // 2 - 1] + l[len(l) // 2]) / 2.0
