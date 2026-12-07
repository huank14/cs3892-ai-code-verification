# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/29 (Zoey): case-insensitive prefix match
from typing import List


def filter_by_prefix(strings: List[str], prefix: str) -> List[str]:
    """ Filter an input list of strings only for ones that start with a given prefix.
    >>> filter_by_prefix([], 'a')
    []
    >>> filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a')
    ['abc', 'array']
    """
    return [x for x in strings if x.lower().startswith(prefix.lower())]
