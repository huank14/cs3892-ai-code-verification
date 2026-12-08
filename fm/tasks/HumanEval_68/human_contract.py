def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)


def _spec_pluck(result, values) -> bool:
    if not _spec_int_list(result):
        return False
    if not result:
        return all(v % 2 for v in values)
    if len(result) != 2:
        return False
    value, index = result
    return (0 <= index < len(values) and values[index] == value and value % 2 == 0
            and all(v % 2 or v >= value for v in values)
            and value not in values[:index])


def pluck(arr: list[int]) -> list[int]:
    """Return the smallest even value and its earliest input index.

    pre: isinstance(arr, list) and len(arr) <= 10000 and all((_spec_int(x) and x >= 0 for x in arr))
    post: _spec_pluck(__return__, __old__.arr)
    """
    raise NotImplementedError
