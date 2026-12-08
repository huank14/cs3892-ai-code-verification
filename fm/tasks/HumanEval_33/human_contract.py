def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)


def _spec_thirds(result, original) -> bool:
    return (_spec_int_list(result)
            and result[::3] == sorted(original[::3])
            and result[1::3] == original[1::3]
            and result[2::3] == original[2::3])


def sort_third(l: list[int]) -> list[int]:
    """Return a new list with only the multiples-of-three positions sorted.

    pre: isinstance(l, list) and all((_spec_int(x) for x in l))
    post: __return__ is not l and _spec_thirds(__return__, __old__.l)
    """
    raise NotImplementedError
