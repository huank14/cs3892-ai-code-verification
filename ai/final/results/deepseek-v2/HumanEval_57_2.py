from typing import Any


def monotonic(l: list[Any]) -> bool:
    """Return True if list elements are monotonically increasing or decreasing.

    pre: isinstance(l, list)
    post: __return__ is True or __return__ is False
    post: __return__ == (all(l[i] <= l[i + 1] for i in range(len(l) - 1)) or all(l[i] >= l[i + 1] for i in range(len(l) - 1)))

    >>> monotonic([1, 2, 4, 20])
    True
    >>> monotonic([1, 20, 4, 10])
    False
    >>> monotonic([4, 1, 0, -10])
    True
    >>> monotonic([])
    True
    >>> monotonic([1, 1, 2, 2])
    True
    """
    increasing = True
    decreasing = True

    for a, b in zip(l, l[1:]):
        increasing = increasing and a <= b
        decreasing = decreasing and a >= b

    return increasing or decreasing
