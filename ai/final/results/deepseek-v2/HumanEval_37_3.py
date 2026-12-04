from typing import Any, List


def sort_even(l: List[Any]) -> List[Any]:
    """Return a copy of l with the values at even indices sorted ascending.

    pre: isinstance(l, list)
    post: isinstance(__return__, list)
    post: len(__return__) == len(l)
    post: all(__return__[i] == l[i] for i in range(1, len(l), 2))
    post: __return__[::2] == sorted(l[::2])
    """
    result = list(l)
    result[::2] = sorted(l[::2])
    return result
