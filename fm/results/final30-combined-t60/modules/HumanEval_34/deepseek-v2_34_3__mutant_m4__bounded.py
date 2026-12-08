# Composed by fm/pipeline. contract=deepseek-v2_34_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_34_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_34/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import Any
def _is_sortable(seq: list) -> bool:
    try:
        sorted(seq)
    except TypeError:
        return False
    return True
def _contains(seq: list, item: Any) -> bool:
    for x in seq:
        if x == item:
            return True
    return False
def _unique_preserve_order(l: list) -> list:
    out = []
    for x in l:
        if not _contains(out, x):
            out.append(x)
    return out
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/34 (Zoey): repeated values removed entirely


def unique(l: list) -> list:
    """Return sorted unique elements in a list

    >>> unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    [0, 2, 3, 5, 9, 123]

    pre: len(l) <= 4
    pre: isinstance(l, list) and _is_sortable(l)
    post: __return__ == sorted(_unique_preserve_order(l))
    post: len(__return__) == len(_unique_preserve_order(l))
    post: all(_contains(l, x) for x in __return__)
    post: all(_contains(__return__, x) for x in l)
    post: all(__return__[i] != __return__[i + 1] for i in range(len(__return__) - 1))
    """
    return sorted(x for x in l if l.count(x) == 1)
