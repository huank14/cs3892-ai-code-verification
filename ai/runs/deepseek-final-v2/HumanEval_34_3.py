from typing import Any


def _is_sortable(seq: list) -> bool:
    try:
        sorted(seq)
    except TypeError:
        return False
    return True


def _contains(seq: list, item: Any) -> bool:
    for x in seq:
        if x == item:
            return True
    return False


def _unique_preserve_order(l: list) -> list:
    out = []
    for x in l:
        if not _contains(out, x):
            out.append(x)
    return out


def unique(l: list) -> list:
    """Return sorted unique elements in a list

    >>> unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    [0, 2, 3, 5, 9, 123]

    pre: isinstance(l, list) and _is_sortable(l)
    post: __return__ == sorted(_unique_preserve_order(l))
    post: len(__return__) == len(_unique_preserve_order(l))
    post: all(_contains(l, x) for x in __return__)
    post: all(_contains(__return__, x) for x in l)
    post: all(__return__[i] != __return__[i + 1] for i in range(len(__return__) - 1))
    """
    return sorted(_unique_preserve_order(l))
