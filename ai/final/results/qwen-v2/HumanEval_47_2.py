from typing import Any


def median(l: list) -> Any:
    """Return median of elements in the list l.

    pre: len(l) > 0
    pre: all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in l)
    post: isinstance(__return__, (int, float))
    post: (len(l) % 2 == 1) and (len(l) == 1) and (__return__ == l[0])
    post: (len(l) % 2 == 1) and (len(l) > 1) and (__return__ == sorted(l)[len(l) // 2])
    post: (len(l) % 2 == 0) and (__return__ == (sorted(l)[len(l) // 2 - 1] + sorted(l)[len(l) // 2]) / 2.0)
    """
    s = sorted(l)
    n = len(s)
    mid = n // 2
    if n % 2 == 1:
        return s[mid]
    else:
        return (s[mid - 1] + s[mid]) / 2.0
