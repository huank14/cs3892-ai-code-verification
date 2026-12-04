def unique(l: list) -> list:
    """Return sorted unique elements in a list.

    >>> unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    [0, 2, 3, 5, 9, 123]

    pre: isinstance(l, list)
    post: isinstance(__return__, list)
    post: sorted(__return__) == __return__
    post: len(__return__) == len(set(l))
    post: set(__return__) == set(l)
    post: all(__return__[i] <= __return__[i + 1] for i in range(len(__return__) - 1)) if len(__return__) > 1 else True
    post: all(l[i] not in __return__ or l[i] in l for i in range(len(l)))
    post: all(x in set(l) for x in __return__)
    """
    return sorted(set(l))
