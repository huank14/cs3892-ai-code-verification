from typing import List, Tuple

def get_row(lst: List[List[int]], x: int) -> List[Tuple[int, int]]:
    """
    Finds all occurrences of integer x in a jagged 2D list and returns their
    coordinates sorted by row ascending, then by column descending within each row.

    pre: isinstance(lst, list)
    pre: all(isinstance(row, list) for row in lst)
    pre: all(isinstance(v, int) for row in lst for v in row)
    pre: isinstance(x, int)

    post: __return__ == sorted(
        [(i, j) for i in range(len(lst)) for j in range(len(lst[i])) if lst[i][j] == x],
        key=lambda c: (c[0], -c[1])
    )
    post: isinstance(__return__, list)
    post: all(isinstance(t, tuple) and len(t) == 2 for t in __return__)
    post: all(isinstance(r, int) and isinstance(c, int) for r, c in __return__)
    post: all(lst[r][c] == x for r, c in __return__)
    post: all(0 <= r < len(lst) and 0 <= c < len(lst[r]) for r, c in __return__)
    post: len(__return__) == sum(1 for i in range(len(lst)) for j in range(len(lst[i])) if lst[i][j] == x)
    post: all(a[0] < b[0] or (a[0] == b[0] and a[1] > b[1]) for i, a in enumerate(__return__) for b in __return__[i+1:])
    """
    result = []
    for i in range(len(lst)):
        row = lst[i]
        # Collect all column indices in this row where value equals x
        cols = []
        for j in range(len(row)):
            if row[j] == x:
                cols.append(j)
        # Sort columns in descending order
        cols.sort(reverse=True)
        for c in cols:
            result.append((i, c))
    return result
