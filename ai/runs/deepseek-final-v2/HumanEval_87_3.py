from typing import List, Tuple


def get_row(lst: List[List[object]], x: int) -> List[Tuple[int, int]]:
    """
    Return coordinates of all occurrences of x in a jagged 2D list.

    Coordinates are (row, column) with zero-based indices.
    Results are ordered by row ascending, then by column descending.

    pre: isinstance(lst, list) and all(isinstance(row, list) for row in lst) and isinstance(x, int)
    post: isinstance(__return__, list)
    post: all(isinstance(pair, tuple) and len(pair) == 2 and isinstance(pair[0], int) and isinstance(pair[1], int) for pair in __return__)
    post: __return__ == sorted([(i, j) for i, row in enumerate(lst) for j, value in enumerate(row) if value == x], key=lambda p: (p[0], -p[1]))
    """
    return sorted(
        [(i, j) for i, row in enumerate(lst) for j, value in enumerate(row) if value == x],
        key=lambda p: (p[0], -p[1]),
    )
