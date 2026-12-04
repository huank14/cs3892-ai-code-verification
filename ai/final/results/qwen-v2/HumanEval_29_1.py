from typing import List


def filter_by_prefix(strings: List[str], prefix: str) -> List[str]:
    """Filter an input list of strings only for ones that start with a given prefix.

    >>> filter_by_prefix([], 'a')
    []
    >>> filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a')
    ['abc', 'array']

    pre: isinstance(strings, list)
    pre: all(isinstance(s, str) for s in strings)
    pre: isinstance(prefix, str)
    post: isinstance(__return__, list)
    post: all(isinstance(s, str) for s in __return__)
    post: all(s.startswith(prefix) for s in __return__)
    post: all(s in strings for s in __return__)
    post: len(__return__) == len([s for s in strings if s.startswith(prefix)])
    post: __return__ == [s for s in strings if s.startswith(prefix)]
    """
    return [s for s in strings if s.startswith(prefix)]
