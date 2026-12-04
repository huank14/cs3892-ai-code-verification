from typing import List


def filter_by_substring(strings: List[str], substring: str) -> List[str]:
    """Filter an input list of strings only for ones that contain given substring.

    pre: isinstance(substring, str)
    pre: all(isinstance(s, str) for s in strings)
    post: isinstance(__return__, list)
    post: __return__ == [s for s in strings if substring in s]

    >>> filter_by_substring([], 'a')
    []
    >>> filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a')
    ['abc', 'bacd', 'array']
    """
    return [s for s in strings if substring in s]
