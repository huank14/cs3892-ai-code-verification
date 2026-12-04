from typing import Any


def sort_third(l: list[Any]) -> list[Any]:
    """Return a copy of ``l`` with elements at indices divisible by 3 sorted.

    >>> sort_third([1, 2, 3])
    [1, 2, 3]
    >>> sort_third([5, 6, 3, 4, 8, 9, 2])
    [2, 6, 3, 4, 8, 9, 5]

    pre: isinstance(l, list)
    post: len(__return__) == len(l)
    post: all(__return__[i] == l[i] for i in range(len(l)) if i % 3 != 0)
    post: [__return__[i] for i in range(0, len(l), 3)] == sorted([l[i] for i in range(0, len(l), 3)])
    """
    result = list(l)
    result[0::3] = sorted(l[0::3])
    return result
