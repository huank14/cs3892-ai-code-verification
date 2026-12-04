def monotonic(l: list) -> bool:
    """Return True if list elements are monotonically increasing or decreasing.

    pre: isinstance(l, list)
    pre: len(l) < 2 or all(isinstance(l[i], (int, float)) for i in range(len(l)))
    post: (__return__ is True) == (
        (len(l) < 2) or
        (all(l[i] <= l[i + 1] for i in range(len(l) - 1))) or
        (all(l[i] >= l[i + 1] for i in range(len(l) - 1)))
    )
    """
    if len(l) < 2:
        return True
    increasing = True
    decreasing = True
    for i in range(len(l) - 1):
        if l[i] < l[i + 1]:
            decreasing = False
        elif l[i] > l[i + 1]:
            increasing = False
        if not increasing and not decreasing:
            return False
    return increasing or decreasing
