from typing import Any, List, Tuple


def get_row(lst: List[List[Any]], x: int) -> List[Tuple[int, int]]:
    """
    Return coordinates of all occurrences of x in the nested list lst.

    Coordinates are (row, column), zero-based. Results are ordered by row
    ascending, and within each row by column descending.

    pre: isinstance(lst, list)
    pre: all(isinstance(row, list) for row in lst)
    pre: isinstance(x, int)
    post: __return__ == sorted(((r, c) for r in range(len(lst)) for c in range(len(lst[r])) if lst[r][c] == x), key=lambda p: (p[0], -p[1]))
    """
    result: List[Tuple[int, int]] = []
    for row_index, row in enumerate(lst):
        for col_index, value in enumerate(row):
            if value == x:
                result.append((row_index, col_index))
    result.sort(key=lambda pos: (pos[0], -pos[1]))
    return result
