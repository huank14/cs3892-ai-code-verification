from typing import Any


def common(l1: list, l2: list):
    """Return sorted unique common elements for two lists.

    >>> common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121])
    [1, 5, 653]
    >>> common([5, 3, 2, 8], [3, 2])
    [2, 3]

    pre: isinstance(l1, list) and isinstance(l2, list)
    post: isinstance(__return__, list)
    post: __return__ == sorted(set(l1) & set(l2))
    post: all(__return__[i] <= __return__[i + 1] for i in range(len(__return__) - 1)) if len(__return__) >= 2 else True
    post: len(set(__return__)) == len(__return__)
    post: all(x in l1 and x in l2 for x in __return__)
    """
    return sorted(set(l1) & set(l2))
