def monotonic(l: list) -> bool:
    """Return True if list elements are monotonically increasing or decreasing.

    >>> monotonic([1, 2, 4, 20])
    True
    >>> monotonic([1, 20, 4, 10])
    False
    >>> monotonic([4, 1, 0, -10])
    True

    pre: isinstance(l, list)
    post: isinstance(__return__, bool)
    post: __return__ == (all(a <= b for a, b in zip(l, l[1:])) or all(a >= b for a, b in zip(l, l[1:])))
    """
    return all(a <= b for a, b in zip(l, l[1:])) or all(a >= b for a, b in zip(l, l[1:]))
