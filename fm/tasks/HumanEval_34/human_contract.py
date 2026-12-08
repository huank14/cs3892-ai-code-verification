def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)


def unique(l: list[int]) -> list[int]:
    """Return the distinct input values in increasing order.

    pre: isinstance(l, list) and all((_spec_int(x) for x in l))
    post: _spec_int_list(__return__) and set(__return__) == set(__old__.l) and all(a < b for a, b in zip(__return__, __return__[1:]))
    """
    raise NotImplementedError
