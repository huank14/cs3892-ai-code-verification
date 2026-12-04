from typing import Any, List, Tuple


def _expected_get_row(lst: List[List[Any]], x: int) -> List[Tuple[int, int]]:
    return [
        (row_index, col_index)
        for row_index, row in enumerate(lst)
        for col_index in range(len(row) - 1, -1, -1)
        if row[col_index] == x
    ]


def get_row(lst: List[List[Any]], x: int) -> List[Tuple[int, int]]:
    """
    Return coordinates of all occurrences of x in the nested list lst.

    Coordinates are zero-based (row, column) tuples, sorted by row ascending
    and then by column descending within each row.

    Examples:
    get_row([
      [1,2,3,4,5,6],
      [1,2,3,4,1,6],
      [1,2,3,4,5,1]
    ], 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]
    get_row([], 1) == []
    get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]

    pre: isinstance(lst, list) and all(isinstance(row, list) for row in lst) and isinstance(x, int)
    post: __return__ == _expected_get_row(lst, x)
    post: all(isinstance(coord, tuple) and len(coord) == 2 and isinstance(coord[0], int) and isinstance(coord[1], int) for coord in __return__)
    post: all(0 <= r < len(lst) and 0 <= c < len(lst[r]) and lst[r][c] == x for r, c in __return__)
    post: all(__return__[i][0] < __return__[i + 1][0] or (__return__[i][0] == __return__[i + 1][0] and __return__[i][1] > __return__[i + 1][1]) for i in range(len(__return__) - 1))
    """
    result: List[Tuple[int, int]] = []
    for row_index, row in enumerate(lst):
        for col_index in range(len(row) - 1, -1, -1):
            if row[col_index] == x:
                result.append((row_index, col_index))
    return result
