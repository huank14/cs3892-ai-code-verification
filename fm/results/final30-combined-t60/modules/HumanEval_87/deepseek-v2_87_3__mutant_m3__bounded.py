# Composed by fm/pipeline. contract=deepseek-v2_87_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_87_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_87/mutants/m3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(lst) <= 2 and all(len(r) <= 3 for r in lst)
# --- contract helpers ---
from typing import List, Tuple
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/87 (Zoey): rows sorted in descending order

def get_row(lst: List[List[object]], x: int) -> List[Tuple[int, int]]:
    """
    Return coordinates of all occurrences of x in a jagged 2D list.

    Coordinates are (row, column) with zero-based indices.
    Results are ordered by row ascending, then by column descending.

    pre: len(lst) <= 2 and all(len(r) <= 3 for r in lst)
    pre: isinstance(lst, list) and all(isinstance(row, list) for row in lst) and isinstance(x, int)
    post: isinstance(__return__, list)
    post: all(isinstance(pair, tuple) and len(pair) == 2 and isinstance(pair[0], int) and isinstance(pair[1], int) for pair in __return__)
    post: __return__ == sorted([(i, j) for i, row in enumerate(lst) for j, value in enumerate(row) if value == x], key=lambda p: (p[0], -p[1]))
    """
    coords = [(i, j) for i in range(len(lst)) for j in range(len(lst[i])) if lst[i][j] == x]
    return sorted(sorted(coords, key=lambda x: x[1], reverse=True), key=lambda x: x[0], reverse=True)
