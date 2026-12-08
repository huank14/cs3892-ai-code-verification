def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def _spec_monotonic(values) -> bool:
    return (all(a <= b for a, b in zip(values, values[1:]))
            or all(a >= b for a, b in zip(values, values[1:])))


def monotonic(l: list[int]) -> bool:
    """Recognize weakly increasing and weakly decreasing sequences.

    pre: isinstance(l, list) and all((_spec_int(x) for x in l))
    post: isinstance(__return__, bool) and __return__ == _spec_monotonic(__old__.l)
    """
    raise NotImplementedError
