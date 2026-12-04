def monotonic(l: list) -> bool:
    """Return True is list elements are monotonically increasing or decreasing.

    >>> monotonic([1, 2, 4, 20])
    True
    >>> monotonic([1, 20, 4, 10])
    False
    >>> monotonic([4, 1, 0, -10])
    True

    pre: isinstance(l, list)
    post: __return__ is True or __return__ is False
    post: len(l) <= 1 -> __return__ is True
    post: len(l) >= 2 and all(l[i] <= l[i + 1] for i in range(len(l) - 1)) -> __return__ is True
    post: len(l) >= 2 and all(l[i] >= l[i + 1] for i in range(len(l) - 1)) -> __return__ is True
    post: len(l) >= 2 and not all(l[i] <= l[i + 1] for i in range(len(l) - 1)) and not all(l[i] >= l[i + 1] for i in range(len(l) - 1)) -> __return__ is False
    """
    if len(l) <= 1:
        return True

    increasing = all(l[i] <= l[i + 1] for i in range(len(l) - 1))
    decreasing = all(l[i] >= l[i + 1] for i in range(len(l) - 1))

    return increasing or decreasing
