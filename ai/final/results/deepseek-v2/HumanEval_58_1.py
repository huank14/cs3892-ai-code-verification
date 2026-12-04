from typing import Any


def _contains(seq: list, value: Any) -> bool:
    return any(item == value for item in seq)


def _unique_common(l1: list, l2: list) -> list:
    result = []
    for item in l1:
        if _contains(l2, item) and not _contains(result, item):
            result.append(item)
    return result


def common(l1: list, l2: list) -> list:
    """Return sorted unique common elements for two lists.
    >>> common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121])
    [1, 5, 653]
    >>> common([5, 3, 2, 8], [3, 2])
    [2, 3]

    pre: isinstance(l1, list) and isinstance(l2, list)
    post: __return__ == sorted(_unique_common(l1, l2))
    post: all(_contains(l1, x) and _contains(l2, x) for x in __return__)
    post: all(not _contains(__return__[:i], x) for i, x in enumerate(__return__))
    post: __return__ == sorted(__return__)
    """
    return sorted(_unique_common(l1, l2))
