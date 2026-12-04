from __future__ import annotations


def count_distinct_characters(string: str) -> int:
    """Given a string, find out how many distinct characters (regardless of case) it consists of.

    >>> count_distinct_characters('xyzXYZ')
    3
    >>> count_distinct_characters('Jerry')
    4

    pre: isinstance(string, str)
    post: isinstance(__return__, int)
    post: __return__ >= 0
    post: __return__ == len(set(c.lower() for c in string))
    post: __return__ <= len(set(string))
    post: (len(string) == 0) == (__return__ == 0)
    """
    return len(set(c.lower() for c in string))