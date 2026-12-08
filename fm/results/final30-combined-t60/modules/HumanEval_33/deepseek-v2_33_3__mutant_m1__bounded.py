# Composed by fm/pipeline. contract=deepseek-v2_33_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_33_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_33/mutants/m1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import Any
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m1 of HumanEval/33 (Zoey): third-index values sorted in descending order


def sort_third(l: list[Any]) -> list[Any]:
    """Return a list with values at indices divisible by three sorted.

    pre: len(l) <= 4
    pre: isinstance(l, list)
    post: len(__return__) == len(l)
    post: all(__return__[i] == l[i] for i in range(len(l)) if i % 3 != 0)
    post: [__return__[i] for i in range(0, len(l), 3)] == sorted(l[i] for i in range(0, len(l), 3))
    """
    l = list(l)
    l[::3] = sorted(l[::3], reverse=True)
    return l
