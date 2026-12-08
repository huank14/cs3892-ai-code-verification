# Composed by fm/pipeline. contract=deepseek-v2_87_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_87_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_87/mutants/m3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(lst) <= 2 and all(len(r) <= 3 for r in lst)
# --- contract helpers ---
from typing import Any, List, Tuple
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/87 (Zoey): rows sorted in descending order

def get_row(lst: List[List[Any]], x: int) -> List[Tuple[int, int]]:
    """
    Return coordinates of all occurrences of x in the nested list lst.

    Coordinates are (row, column), zero-based. Results are ordered by row
    ascending, and within each row by column descending.

    pre: len(lst) <= 2 and all(len(r) <= 3 for r in lst)
    pre: isinstance(lst, list)
    pre: all(isinstance(row, list) for row in lst)
    pre: isinstance(x, int)
    post: __return__ == sorted(((r, c) for r in range(len(lst)) for c in range(len(lst[r])) if lst[r][c] == x), key=lambda p: (p[0], -p[1]))
    """
    coords = [(i, j) for i in range(len(lst)) for j in range(len(lst[i])) if lst[i][j] == x]
    return sorted(sorted(coords, key=lambda x: x[1], reverse=True), key=lambda x: x[0], reverse=True)
