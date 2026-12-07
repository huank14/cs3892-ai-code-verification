# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m2 of HumanEval/26 (Zoey): count threshold wrong: nothing survives (<= 1 becomes < 1)
from typing import List


def remove_duplicates(numbers: List[int]) -> List[int]:
    """ From a list of integers, remove all elements that occur more than once.
    Keep order of elements left the same as in the input.
    >>> remove_duplicates([1, 2, 3, 2, 4])
    [1, 3, 4]
    """
    import collections
    c = collections.Counter(numbers)
    return [n for n in numbers if c[n] < 1]
