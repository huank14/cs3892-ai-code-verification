from __future__ import annotations


def how_many_times(string: str, substring: str) -> int:
    """Count overlapping occurrences of substring in string.

    pre: isinstance(string, str)
    pre: isinstance(substring, str)
    post: isinstance(__return__, int)
    post: __return__ == (len(string) + 1 if len(substring) == 0 else sum(1 for i in range(len(string) - len(substring) + 1) if string[i:i + len(substring)] == substring))
    """
    if len(substring) == 0:
        return len(string) + 1

    count = 0
    for i in range(len(string) - len(substring) + 1):
        if string[i:i + len(substring)] == substring:
            count += 1
    return count
