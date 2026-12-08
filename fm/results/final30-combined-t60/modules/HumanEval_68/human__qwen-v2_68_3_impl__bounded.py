# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_68/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_68_3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(arr) <= 4
# --- contract helpers ---
def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)
def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)
def _spec_pluck(result, values) -> bool:
    if not _spec_int_list(result):
        return False
    if not result:
        return all(v % 2 for v in values)
    if len(result) != 2:
        return False
    value, index = result
    return (0 <= index < len(values) and values[index] == value and value % 2 == 0
            and all(v % 2 or v >= value for v in values)
            and value not in values[:index])
# --- implementation ---
from typing import List


def pluck(arr: list[int]) -> list[int]:
    """Return the smallest even value and its earliest input index.

    pre: len(arr) <= 4
    pre: isinstance(arr, list) and len(arr) <= 10000 and all((_spec_int(x) and x >= 0 for x in arr))
    post: _spec_pluck(__return__, __old__.arr)
    """
    even_nodes = [(x, i) for i, x in enumerate(arr) if x % 2 == 0]
    if not even_nodes:
        return []
    min_val = min(x for x, _ in even_nodes)
    min_idx = min(i for x, i in even_nodes if x == min_val)
    return [min_val, min_idx]