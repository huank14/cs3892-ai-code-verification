def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)


def sort_even(l: list[int]) -> list[int]:
    """Sort the even-indexed values and retain every odd-indexed value.

    pre: isinstance(l, list) and all((_spec_int(x) for x in l))
    post: _spec_int_list(__return__) and __return__[::2] == sorted(__old__.l[::2]) and __return__[1::2] == __old__.l[1::2]
    """
    raise NotImplementedError
