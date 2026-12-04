from typing import List


def filter_by_substring(strings: List[str], substring: str) -> List[str]:
    """Filter an input list of strings only for ones that contain given substring

    pre: isinstance(strings, list) and all(isinstance(s, str) for s in strings) and isinstance(substring, str)
    post: all(isinstance(s, str) for s in __return__)
    post: all(substring in s for s in __return__)
    post: all(s in strings for s in __return__)
    post: len(__return__) == len([s for s in strings if substring in s])
    post: __return__ == [s for s in strings if substring in s]

    >>> filter_by_substring([], 'a')
    []
    >>> filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a')
    ['abc', 'bacd', 'array']
    """
    return [s for s in strings if substring in s]