# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m1 of HumanEval/26 (Zoey): keeps one copy of each value (deduplication)
from typing import List


def remove_duplicates(numbers: List[int]) -> List[int]:
    """ From a list of integers, remove all elements that occur more than once.
    Keep order of elements left the same as in the input.
    >>> remove_duplicates([1, 2, 3, 2, 4])
    [1, 3, 4]
    """
    import collections
    c = collections.Counter(numbers)
    return list(dict.fromkeys(numbers))
