from typing import List


def filter_by_substring(strings: List[str], substring: str) -> List[str]:
    """Filter an input list of strings only for ones that contain given substring.

    >>> filter_by_substring([], 'a')
    []
    >>> filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a')
    ['abc', 'bacd', 'array']

    pre: isinstance(strings, list) and all(isinstance(s, str) for s in strings) and isinstance(substring, str)
    post: __return__ == [s for s in strings if substring in s]
    post: isinstance(__return__, list) and all(isinstance(s, str) for s in __return__)
    """
    return [s for s in strings if substring in s]
