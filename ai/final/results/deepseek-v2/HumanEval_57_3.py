from typing import Any


def _comparable(a: Any, b: Any) -> bool:
    try:
        a <= b
        a >= b
    except TypeError:
        return False
    return True


def _non_decreasing(l: list) -> bool:
    return all(l[i] <= l[i + 1] for i in range(len(l) - 1))


def _non_increasing(l: list) -> bool:
    return all(l[i] >= l[i + 1] for i in range(len(l) - 1))


def monotonic(l: list) -> bool:
    """Return True if list elements are monotonically increasing or decreasing.

    pre: isinstance(l, list)
    pre: all(_comparable(l[i], l[i + 1]) for i in range(len(l) - 1))
    post: type(__return__) is bool
    post: __return__ == (_non_decreasing(l) or _non_increasing(l))

    >>> monotonic([1, 2, 4, 20])
    True
    >>> monotonic([1, 20, 4, 10])
    False
    >>> monotonic([4, 1, 0, -10])
    True
    """
    return _non_decreasing(l) or _non_increasing(l)
