from typing import List


def remove_duplicates(numbers: List[int]) -> List[int]:
    """
    From a list of integers, remove all elements that occur more than once.
    Keep order of elements left the same as in the input.

    >>> remove_duplicates([1, 2, 3, 2, 4])
    [1, 3, 4]

    pre:
    __return__ is List[int]
    post:
    len(__return__) == len(set(numbers) - {x for x in numbers if numbers.count(x) > 1})
    all(x in numbers for x in __return__)
    all(numbers.count(x) == 1 for x in __return__)
    __return__ == [x for x in numbers if numbers.count(x) == 1]
    """
    counts = {}
    for num in numbers:
        counts[num] = counts.get(num, 0) + 1
    return [num for num in numbers if counts[num] == 1]