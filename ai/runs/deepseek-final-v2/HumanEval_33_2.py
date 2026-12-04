from typing import Any, List


def sort_third(l: List[Any]) -> List[Any]:
    """Return a copy of ``l`` with the values at indices divisible by 3 sorted.

    The returned list keeps all values at indices not divisible by 3 in their
    original positions. Values at indices 0, 3, 6, ... are replaced by the
    sorted version of the original values at those same indices.

    pre: isinstance(l, list)
    post: isinstance(__return__, list)
    post: len(__return__) == len(l)
    post: __return__[::3] == sorted(l[::3])
    post: __return__[1::3] == l[1::3]
    post: __return__[2::3] == l[2::3]

    >>> sort_third([1, 2, 3])
    [1, 2, 3]
    >>> sort_third([5, 6, 3, 4, 8, 9, 2])
    [2, 6, 3, 4, 8, 9, 5]
    """
    result = list(l)
    result[::3] = sorted(result[::3])
    return result
