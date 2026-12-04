from __future__ import annotations


def count_distinct_characters(string: str) -> int:
    """Return the number of distinct characters in the string, ignoring case.

    >>> count_distinct_characters('xyzXYZ')
    3
    >>> count_distinct_characters('Jerry')
    4

    pre: isinstance(string, str)
    post: isinstance(__return__, int)
    post: __return__ == len(set(string.lower()))
    """
    return len(set(string.lower()))
