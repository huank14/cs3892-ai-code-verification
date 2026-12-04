from typing import List, Optional


def longest(strings: List[str]) -> Optional[str]:
    """
    Out of list of strings, return the longest one. Return the first one in case of multiple
    strings of the same length. Return None in case the input list is empty.
    >>> longest([])

    >>> longest(['a', 'b', 'c'])
    'a'
    >>> longest(['a', 'bb', 'ccc'])
    'ccc'

    pre: isinstance(strings, list) and all(isinstance(s, str) for s in strings)
    post: (len(strings) == 0) or (isinstance(__return__, str) and __return__ in strings)
    post: (len(strings) == 0 and __return__ is None) or (len(strings) > 0 and isinstance(__return__, str) and max(len(s) for s in strings) == len(__return__))
    post: (len(strings) == 0) or (isinstance(__return__, str) and all(len(s) < len(__return__) or strings.index(__return__) <= strings.index(s) for s in strings if len(s) == len(__return__)))
    """
    if not strings:
        return None
    best = strings[0]
    for s in strings[1:]:
        if len(s) > len(best):
            best = s
    return best
