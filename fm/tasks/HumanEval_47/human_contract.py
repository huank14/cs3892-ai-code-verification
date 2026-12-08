def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def _spec_median(result, values) -> bool:
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return _spec_int(result) and result == ordered[middle]
    if not isinstance(result, float):
        return False
    # Divide two integers so a representable mean survives an oversized sum.
    try:
        midpoint = (ordered[middle - 1] + ordered[middle]) / 2
    except OverflowError:
        return False
    return result == midpoint


def median(l: list[int]) -> int | float:
    """Return the middle order statistic or the floating-point midpoint.

    pre: isinstance(l, list) and len(l) > 0 and all((_spec_int(x) for x in l))
    post: _spec_median(__return__, __old__.l)
    """
    raise NotImplementedError
