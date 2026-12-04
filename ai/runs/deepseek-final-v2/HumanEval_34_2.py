def _sorted_unique_reference(l: list) -> list:
    ordered = sorted(l)
    result: list = []
    for item in ordered:
        if not result or item != result[-1]:
            result.append(item)
    return result


def unique(l: list) -> list:
    """Return sorted unique elements in a list.

    pre: isinstance(l, list)
    post: isinstance(__return__, list)
    post: __return__ == _sorted_unique_reference(l)

    >>> unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    [0, 2, 3, 5, 9, 123]
    """
    return _sorted_unique_reference(l)
