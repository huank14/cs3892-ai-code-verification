from typing import List, Tuple

def get_row(lst: List[List[int]], x: int) -> List[Tuple[int, int]]:
    """
    Find all occurrences of integer x in the 2D nested list lst and return their coordinates.

    pre:
        all(isinstance(row, list) for row in lst)
    post:
        __return__ == sorted(
            [(i, j) for i, row in enumerate(lst) for j, val in enumerate(row) if val == x],
            key=lambda c: (c[0], -c[1])
        )
        all(isinstance(c, tuple) and len(c) == 2 for c in __return__)
        all(isinstance(c[0], int) and isinstance(c[1], int) for c in __return__)
        __return__ == [] if lst == [] else True
        if __return__ != []:
            all(__return__[i][0] < __return__[i+1][0] or (__return__[i][0] == __return__[i+1][0] and __return__[i][1] >= __return__[i+1][1]) for i in range(len(__return__) - 1))
        else:
            True
    """
    result = []
    for i, row in enumerate(lst):
        for j, val in enumerate(row):
            if val == x:
                result.append((i, j))
    # Sort by row ascending, then by column descending
    result.sort(key=lambda c: (c[0], -c[1]))
    return result