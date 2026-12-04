from typing import List
from collections import Counter


def remove_duplicates(numbers: List[int]) -> List[int]:
    """
    From a list of integers, remove all elements that occur more than once.
    Keep order of elements left the same as in the input.

    pre: isinstance(numbers, list) and all(isinstance(x, int) for x in numbers)
    post: isinstance(__return__, list) and all(isinstance(x, int) for x in __return__)
    post: all(numbers.count(x) == 1 for x in __return__)
    post: __return__ == [x for x in numbers if numbers.count(x) == 1]

    >>> remove_duplicates([1, 2, 3, 2, 4])
    [1, 3, 4]
    """
    counts = Counter(numbers)
    return [x for x in numbers if counts[x] == 1]
