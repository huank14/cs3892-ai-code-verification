# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_34/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_34_3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)
def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)
# --- implementation ---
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


def unique(l: list[int]) -> list[int]:
    """Return the distinct input values in increasing order.

    pre: len(l) <= 4
    pre: isinstance(l, list) and all((_spec_int(x) for x in l))
    post: _spec_int_list(__return__) and set(__return__) == set(__old__.l) and all(a < b for a, b in zip(__return__, __return__[1:]))
    """
    return sorted(_unique_preserve_order(l))
