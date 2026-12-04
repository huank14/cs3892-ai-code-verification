def monotonic(l: list) -> bool:
    """Return True if list elements are monotonically increasing or decreasing.

    >>> monotonic([1, 2, 4, 20])
    True
    >>> monotonic([1, 20, 4, 10])
    False
    >>> monotonic([4, 1, 0, -10])
    True

    pre: all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in l)
    post: __return__ == (all(l[i] <= l[i + 1] for i in range(len(l) - 1)) if len(l) < 2 else True) or \
        __return__ == (all(l[i] >= l[i + 1] for i in range(len(l) - 1)) if len(l) < 2 else True) or \
        __return__ == (all(l[i] <= l[i + 1] for i in range(len(l) - 1)) or all(l[i] >= l[i + 1] for i in range(len(l) - 1)))
    post: isinstance(__return__, bool)
    """
    if len(l) < 2:
        return True
    increasing = all(l[i] <= l[i + 1] for i in range(len(l) - 1))
    decreasing = all(l[i] >= l[i + 1] for i in range(len(l) - 1))
    return increasing or decreasing
