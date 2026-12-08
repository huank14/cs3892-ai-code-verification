def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def _spec_second(result, values) -> bool:
    if result is None:
        return len(set(values)) < 2
    return (_spec_int(result) and result in values
            and len({v for v in values if v < result}) == 1)


def next_smallest(lst: list[int]) -> int | None:
    """Return the second distinct smallest value when it exists.

    pre: isinstance(lst, list) and all((_spec_int(x) for x in lst))
    post: _spec_second(__return__, __old__.lst)
    """
    raise NotImplementedError
