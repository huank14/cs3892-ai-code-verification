def median(l: list):
    """Return the median of elements in the list l.

    pre:
    len(l) > 0
    post:
    __return__ == (sorted(l)[(len(l) - 1) // 2] + sorted(l)[len(l) // 2]) / 2 if len(l) % 2 == 0 else sorted(l)[len(l) // 2]
    """
    if not l:
        raise ValueError("list must not be empty")
    s = sorted(l)
    n = len(s)
    if n % 2 == 1:
        return s[n // 2]
    else:
        return (s[n // 2 - 1] + s[n // 2]) / 2