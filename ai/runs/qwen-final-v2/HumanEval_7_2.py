from typing import List


def filter_by_substring(strings: List[str], substring: str) -> List[str]:
    """ Filter an input list of strings only for ones that contain given substring

    >>> filter_by_substring([], 'a')
    []
    >>> filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a')
    ['abc', 'bacd', 'array']

    pre:
    isinstance(strings, list)
    all(isinstance(s, str) for s in strings)
    isinstance(substring, str)
    post:
    isinstance(__return__, list)
    all(isinstance(s, str) for s in __return__)
    all(substring in s for s in __return__)
    all(s in strings for s in __return__)
    len(__return__) == len([s for s in strings if substring in s])
    """
    return [s for s in strings if substring in s]
