# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/14 (Zoey): longest to shortest
from typing import List


def all_prefixes(string: str) -> List[str]:
    """ Return list of all prefixes from shortest to longest of the input string
    >>> all_prefixes('abc')
    ['a', 'ab', 'abc']
    """
    result = []

    for i in range(len(string)):
        result.append(string[:i+1])
    return result[::-1]
