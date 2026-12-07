# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m1 of HumanEval/5 (Zoey): trailing delimiter after the last element
from typing import List


def intersperse(numbers: List[int], delimeter: int) -> List[int]:
    """ Insert a number 'delimeter' between every two consecutive elements of input list `numbers'
    >>> intersperse([], 4)
    []
    >>> intersperse([1, 2, 3], 4)
    [1, 4, 2, 4, 3]
    """
    if not numbers:
        return []

    result = []

    for n in numbers:
        result.append(n)
        result.append(delimeter)


    return result
