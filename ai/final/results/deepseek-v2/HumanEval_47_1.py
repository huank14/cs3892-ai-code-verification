from typing import List, Union

Number = Union[int, float]

def median(l: List[Number]) -> Number:
    """Return median of elements in the list l.

    >>> median([3, 1, 2, 4, 5])
    3
    >>> median([-10, 4, 6, 1000, 10, 20])
    15.0

    pre: len(l) > 0
    pre: all(isinstance(x, (int, float)) for x in l)
    post: (__return__ == sorted(l)[len(l) // 2]) if len(l) % 2 == 1 else (__return__ == (sorted(l)[len(l) // 2 - 1] + sorted(l)[len(l) // 2]) / 2)
    """
    s = sorted(l)
    n = len(s)
    mid = n // 2
    if n % 2 == 1:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2
