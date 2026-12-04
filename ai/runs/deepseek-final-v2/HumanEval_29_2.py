from typing import List


def filter_by_prefix(strings: List[str], prefix: str) -> List[str]:
    """Filter an input list of strings only for ones that start with a given prefix.

    pre: isinstance(strings, list) and all(isinstance(s, str) for s in strings) and isinstance(prefix, str)
    post: __return__ == [s for s in strings if s.startswith(prefix)]

    >>> filter_by_prefix([], 'a')
    []
    >>> filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a')
    ['abc', 'array']
    """
    return [s for s in strings if s.startswith(prefix)]
