from typing import List
from collections import Counter


def remove_duplicates(numbers: List[int]) -> List[int]:
    """Remove all elements that occur more than once, preserving order.

    pre: isinstance(numbers, list) and all(isinstance(x, int) for x in numbers)
    post: __return__ == [x for x in numbers if numbers.count(x) == 1]
    post: all(isinstance(x, int) for x in __return__)
    post: all(__return__.count(x) == 1 for x in __return__)

    >>> remove_duplicates([1, 2, 3, 2, 4])
    [1, 3, 4]
    """
    counts = Counter(numbers)
    return [x for x in numbers if counts[x] == 1]
