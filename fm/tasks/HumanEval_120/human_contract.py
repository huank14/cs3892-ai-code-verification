def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)


def maximum(arr: list[int], k: int) -> list[int]:
    """Return the largest k original values in ascending order.

    pre: isinstance(arr, list) and 1 <= len(arr) <= 1000 and all((_spec_int(x) and -1000 <= x <= 1000 for x in arr)) and _spec_int(k) and (0 <= k <= len(arr))
    post: _spec_int_list(__return__) and __return__ == sorted(__old__.arr)[len(__old__.arr) - k:]
    """
    raise NotImplementedError
