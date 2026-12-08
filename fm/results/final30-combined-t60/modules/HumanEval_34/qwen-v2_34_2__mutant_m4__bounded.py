# Composed by fm/pipeline. contract=qwen-v2_34_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_34_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_34/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import Any, List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/34 (Zoey): repeated values removed entirely


def unique(l: List[Any]) -> List[Any]:
    """Return sorted unique elements in a list.

    >>> unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    [0, 2, 3, 5, 9, 123]

    pre: len(l) <= 4
    pre: all(isinstance(x, (int, float, str, bool)) or (hasattr(x, '__lt__') and hasattr(x, '__eq__')) for x in l)
    post: len(__return__) == len(set(l))
    post: __return__ == sorted(set(l), key=lambda x: x)
    post: all(__return__[i] < __return__[i + 1] for i in range(len(__return__) - 1))
    post: all(x in __return__ for x in l)
    post: all(x not in __return__[:i] for i, x in enumerate(__return__))
    """
    return sorted(x for x in l if l.count(x) == 1)
