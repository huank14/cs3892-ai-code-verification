from typing import List, Optional


def longest(strings: List[str]) -> Optional[str]:
    """Return the longest string in strings, or None if strings is empty.

    In case of ties, return the first string with the maximum length.

    pre: isinstance(strings, list) and all(isinstance(s, str) for s in strings)
    post: (__return__ is None) == (len(strings) == 0)
    post: strings == [] or __return__ in strings
    post: strings == [] or len(__return__) == max(len(s) for s in strings)
    post: strings == [] or __return__ == strings[min(range(len(strings)), key=lambda i: (-len(strings[i]), i))]

    >>> longest([])

    >>> longest(['a', 'b', 'c'])
    'a'
    >>> longest(['a', 'bb', 'ccc'])
    'ccc'
    """
    if not strings:
        return None
    return max(strings, key=len)
