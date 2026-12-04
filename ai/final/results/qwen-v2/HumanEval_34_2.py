from typing import Any, List


def unique(l: List[Any]) -> List[Any]:
    """Return sorted unique elements in a list.

    >>> unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    [0, 2, 3, 5, 9, 123]

    pre: all(isinstance(x, (int, float, str, bool)) or (hasattr(x, '__lt__') and hasattr(x, '__eq__')) for x in l)
    post: len(__return__) == len(set(l))
    post: __return__ == sorted(set(l), key=lambda x: x)
    post: all(__return__[i] < __return__[i + 1] for i in range(len(__return__) - 1))
    post: all(x in __return__ for x in l)
    post: all(x not in __return__[:i] for i, x in enumerate(__return__))
    """
    return sorted(set(l))