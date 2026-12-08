def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def pairs_sum_to_zero(l: list[int]) -> bool:
    """Decide whether two different positions sum to zero.

    pre: isinstance(l, list) and all((_spec_int(x) for x in l))
    post: isinstance(__return__, bool) and __return__ == any(-v in __old__.l[i + 1:] for i, v in enumerate(__old__.l))
    """
    raise NotImplementedError
