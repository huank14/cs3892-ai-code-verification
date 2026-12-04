from __future__ import annotations


def how_many_times(string: str, substring: str) -> int:
    """Find how many times a given substring can be found in the original string.

    Overlapping occurrences are counted.

    pre: isinstance(string, str) and isinstance(substring, str)
    post: isinstance(__return__, int)
    post: __return__ == sum(1 for i in range(len(string) - len(substring) + 1) if string[i:i + len(substring)] == substring)

    >>> how_many_times('', 'a')
    0
    >>> how_many_times('aaa', 'a')
    3
    >>> how_many_times('aaaa', 'aa')
    3
    >>> how_many_times('abc', '')
    4
    """
    count = 0
    for i in range(len(string) - len(substring) + 1):
        if string[i:i + len(substring)] == substring:
            count += 1
    return count
