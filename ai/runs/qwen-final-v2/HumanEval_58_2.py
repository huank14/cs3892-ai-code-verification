from typing import Any

def common(l1: list, l2: list):
    """Return sorted unique common elements for two lists.

    >>> common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121])
    [1, 5, 653]
    >>> common([5, 3, 2, 8], [3, 2])
    [2, 3]

    Contract:
        pre: isinstance(l1, list)
        pre: isinstance(l2, list)
        post: isinstance(__return__, list)
        post: all(x in set(l1) and x in set(l2) for x in __return__)
        post: __return__ == sorted(set(__return__))
        post: len(__return__) == len(set(__return__))
        post: set(__return__) == set(l1) & set(l2)
    """
    return sorted(set(l1) & set(l2))
