def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)


def remove_duplicates(numbers: list[int]) -> list[int]:
    """Keep the values occurring exactly once, in input order.

    pre: isinstance(numbers, list) and all((_spec_int(x) for x in numbers))
    post: _spec_int_list(__return__) and __return__ == [n for n in __old__.numbers if __old__.numbers.count(n) == 1]
    """
    raise NotImplementedError
