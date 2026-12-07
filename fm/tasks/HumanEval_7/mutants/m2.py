# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m2 of HumanEval/7 (Zoey): filter inverted (keeps strings without the substring)
from typing import List


def filter_by_substring(strings: List[str], substring: str) -> List[str]:
    """ Filter an input list of strings only for ones that contain given substring
    >>> filter_by_substring([], 'a')
    []
    >>> filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a')
    ['abc', 'bacd', 'array']
    """
    return [x for x in strings if substring not in x]
