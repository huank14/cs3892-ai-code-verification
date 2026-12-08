# Composed by fm/pipeline. contract=qwen-v2_87_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_87_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_87/mutants/m3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(lst) <= 2 and all(len(r) <= 3 for r in lst)
# --- contract helpers ---
from typing import List, Tuple
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/87 (Zoey): rows sorted in descending order

def get_row(lst: List[List[int]], x: int) -> List[Tuple[int, int]]:
    """
    You are given a 2 dimensional data, as a nested lists,
    which is similar to matrix, however, unlike matrices,
    each row may contain a different number of columns.
    Given lst, and integer x, find integers x in the list,
    and return list of tuples, [(x1, y1), (x2, y2) ...] such that
    each tuple is a coordinate - (row, columns), starting with 0.
    Sort coordinates initially by rows in ascending order.
    Also, sort coordinates of the row by columns in descending order.
    
    Examples:
    get_row([
      [1,2,3,4,5,6],
      [1,2,3,4,1,6],
      [1,2,3,4,5,1]
    ], 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]
    get_row([], 1) == []
    get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]
    
    pre: len(lst) <= 2 and all(len(r) <= 3 for r in lst)
    pre: isinstance(lst, list)
    pre: all(isinstance(row, list) for row in lst)
    pre: all(isinstance(item, int) for row in lst for item in row)
    pre: isinstance(x, int)
    post: isinstance(__return__, list)
    post: all(isinstance(t, tuple) and len(t) == 2 and isinstance(t[0], int) and isinstance(t[1], int) for t in __return__)
    post: all(lst[r][c] == x for (r, c) in __return__ if r < len(lst) and c < len(lst[r]))
    post: len(__return__) == sum(1 for i in range(len(lst)) for j in range(len(lst[i])) if lst[i][j] == x)
    post: all(__return__[i][0] <= __return__[i+1][0] for i in range(len(__return__)-1))
    post: all(not (__return__[i][0] == __return__[i+1][0] and __return__[i][1] < __return__[i+1][1]) for i in range(len(__return__)-1))
    """
    coords = [(i, j) for i in range(len(lst)) for j in range(len(lst[i])) if lst[i][j] == x]
    return sorted(sorted(coords, key=lambda x: x[1], reverse=True), key=lambda x: x[0], reverse=True)
