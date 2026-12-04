from typing import Any


def _contains(seq: list, value: Any) -> bool:
    """Return True if seq contains value using equality."""
    return any(item == value for item in seq)


def _unique(seq: list) -> list:
    """Return elements from seq with duplicates removed, preserving first occurrence."""
    result = []
    for item in seq:
        if not _contains(result, item):
            result.append(item)
    return result


def common(l1: list, l2: list) -> list:
    """Return sorted unique common elements for two lists.
    >>> common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121])
    [1, 5, 653]
    >>> common([5, 3, 2, 8], [3, 2])
    [2, 3]

    pre: isinstance(l1, list) and isinstance(l2, list)
    post: __return__ == sorted(_unique([x for x in l1 if _contains(l2, x)]))
    post: len(__return__) == len(_unique(__return__))
    post: __return__ == sorted(__return__)
    """
    return sorted(_unique([x for x in l1 if _contains(l2, x)]))
