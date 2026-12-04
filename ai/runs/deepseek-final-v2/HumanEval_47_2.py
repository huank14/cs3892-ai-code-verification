from typing import Union


def median(l: list) -> Union[int, float]:
    """Return median of elements in the list l.

    pre: isinstance(l, list)
    pre: len(l) > 0
    post: __return__ == (sorted(l)[len(l)//2] if len(l) % 2 == 1 else (sorted(l)[len(l)//2 - 1] + sorted(l)[len(l)//2]) / 2)

    >>> median([3, 1, 2, 4, 5])
    3
    >>> median([-10, 4, 6, 1000, 10, 20])
    8.0
    """
    ordered = sorted(l)
    n = len(ordered)
    if n % 2 == 1:
        return ordered[n // 2]
    return (ordered[n // 2 - 1] + ordered[n // 2]) / 2
