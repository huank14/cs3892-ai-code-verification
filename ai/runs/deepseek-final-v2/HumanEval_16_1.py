def count_distinct_characters(string: str) -> int:
    """Return the number of distinct characters in *string*, ignoring case.

    pre: isinstance(string, str)
    post: __return__ == len({character.casefold() for character in string})
    post: type(__return__) is int

    >>> count_distinct_characters('xyzXYZ')
    3
    >>> count_distinct_characters('Jerry')
    4
    """
    return len({character.casefold() for character in string})
