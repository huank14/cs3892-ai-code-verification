from typing import Any, List


def unique(l: List[Any]) -> List[Any]:
    """
    Return sorted unique elements in a list

    >>> unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    [0, 2, 3, 5, 9, 123]

    pre: isinstance(l, list)
    post: __return__ == sorted(__return__)
    post: all(__return__[i] != __return__[i + 1] for i in range(len(__return__) - 1))
    post: all(any(x == y for y in __return__) for x in l)
    post: all(any(x == y for y in l) for x in __return__)
    """
    result: List[Any] = []
    for item in sorted(l):
        if not result or item != result[-1]:
            result.append(item)
    return result
