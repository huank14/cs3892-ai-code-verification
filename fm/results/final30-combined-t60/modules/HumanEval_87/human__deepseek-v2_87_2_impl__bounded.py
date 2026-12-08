# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_87/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_87_2.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(lst) <= 2 and all(len(r) <= 3 for r in lst)
# --- contract helpers ---
def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)
def _spec_coordinates(result, rows, target) -> bool:
    if not isinstance(result, list):
        return False
    if not all(isinstance(p, tuple) and len(p) == 2 and all(_spec_int(i) for i in p) for p in result):
        return False
    return result == [(i, j) for i, row in enumerate(rows)
                      for j in range(len(row) - 1, -1, -1) if row[j] == target]
# --- implementation ---
from typing import Any, List, Tuple


def _expected_get_row(lst: List[List[Any]], x: int) -> List[Tuple[int, int]]:
    return [
        (row_index, col_index)
        for row_index, row in enumerate(lst)
        for col_index in range(len(row) - 1, -1, -1)
        if row[col_index] == x
    ]


def get_row(lst: list[list[int]], x: int) -> list[tuple[int, int]]:
    """List matching coordinates by rising row and falling column.

    pre: len(lst) <= 2 and all(len(r) <= 3 for r in lst)
    pre: isinstance(lst, list) and all((isinstance(r, list) and all((_spec_int(v) for v in r)) for r in lst)) and _spec_int(x)
    post: _spec_coordinates(__return__, __old__.lst, x)
    """
    result: List[Tuple[int, int]] = []
    for row_index, row in enumerate(lst):
        for col_index in range(len(row) - 1, -1, -1):
            if row[col_index] == x:
                result.append((row_index, col_index))
    return result
