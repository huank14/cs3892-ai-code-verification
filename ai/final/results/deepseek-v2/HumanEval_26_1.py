from typing import List


def remove_duplicates(numbers: List[int]) -> List[int]:
    """Remove all elements that occur more than once, preserving input order.

    >>> remove_duplicates([1, 2, 3, 2, 4])
    [1, 3, 4]

    pre: isinstance(numbers, list)
    pre: all(isinstance(x, int) for x in numbers)
    post: isinstance(__return__, list)
    post: all(isinstance(x, int) for x in __return__)
    post: __return__ == [x for x in numbers if numbers.count(x) == 1]
    """
    counts = {}
    for number in numbers:
        counts[number] = counts.get(number, 0) + 1
    return [number for number in numbers if counts[number] == 1]
