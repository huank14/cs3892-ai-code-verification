def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)


def rolling_max(numbers: list[int]) -> list[int]:
    """Return the maximum of every nonempty prefix.

    pre: isinstance(numbers, list) and all((_spec_int(x) for x in numbers))
    post: _spec_int_list(__return__) and __return__ == [max(__old__.numbers[:end]) for end in range(1, len(__old__.numbers) + 1)]
    """
    raise NotImplementedError
