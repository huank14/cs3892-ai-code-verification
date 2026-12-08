def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def _spec_coordinates(result, rows, target) -> bool:
    if not isinstance(result, list):
        return False
    if not all(isinstance(p, tuple) and len(p) == 2 and all(_spec_int(i) for i in p) for p in result):
        return False
    return result == [(i, j) for i, row in enumerate(rows)
                      for j in range(len(row) - 1, -1, -1) if row[j] == target]


def get_row(lst: list[list[int]], x: int) -> list[tuple[int, int]]:
    """List matching coordinates by rising row and falling column.

    pre: isinstance(lst, list) and all((isinstance(r, list) and all((_spec_int(v) for v in r)) for r in lst)) and _spec_int(x)
    post: _spec_coordinates(__return__, __old__.lst, x)
    """
    raise NotImplementedError
