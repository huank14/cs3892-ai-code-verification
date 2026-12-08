def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def below_zero(operations: list[int]) -> bool:
    """Detect a negative balance at any intermediate prefix.

    pre: isinstance(operations, list) and all((_spec_int(x) for x in operations))
    post: isinstance(__return__, bool) and __return__ == any(sum(__old__.operations[:end]) < 0 for end in range(1, len(__old__.operations) + 1))
    """
    raise NotImplementedError
