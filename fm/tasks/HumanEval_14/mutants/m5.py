# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/14 (Zoey): empty prefix added at the start
from typing import List


def all_prefixes(string: str) -> List[str]:
    """ Return list of all prefixes from shortest to longest of the input string
    >>> all_prefixes('abc')
    ['a', 'ab', 'abc']
    """
    result = []

    for i in range(len(string) + 1):
        result.append(string[:i])
    return result
