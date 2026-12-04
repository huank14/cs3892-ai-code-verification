from typing import List, Optional


def longest(strings: List[str]) -> Optional[str]:
    """Out of list of strings, return the longest one. Return the first one in case of multiple
    strings of the same length. Return None in case the input list is empty.

    >>> longest([])

    >>> longest(['a', 'b', 'c'])
    'a'
    >>> longest(['a', 'bb', 'ccc'])
    'ccc'

    pre: isinstance(strings, list) and all(isinstance(s, str) for s in strings)
    post: (not strings and __return__ is None) or (strings and __return__ in strings)
    post: (not strings and __return__ is None) or (strings and __return__ is not None and len(__return__) == max(len(s) for s in strings))
    post: (not strings and __return__ is None) or (strings and __return__ is not None and all(len(s) < len(__return__) for s in strings[:strings.index(__return__)]))
    """
    return max(strings, key=len) if strings else None
