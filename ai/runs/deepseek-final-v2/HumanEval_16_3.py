def count_distinct_characters(string: str) -> int:
    """Return the number of distinct characters in *string*, ignoring case.

    >>> count_distinct_characters('xyzXYZ')
    3
    >>> count_distinct_characters('Jerry')
    4
    >>> count_distinct_characters('')
    0

    pre: isinstance(string, str)
    post: __return__ == len({ch.casefold() for ch in string})
    post: 0 <= __return__ <= len(string)
    """
    return len({ch.casefold() for ch in string})
