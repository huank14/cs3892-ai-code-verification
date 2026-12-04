from typing import List


def intersperse(numbers: List[int], delimeter: int) -> List[int]:
    """Insert a number 'delimeter' between every two consecutive elements of input list `numbers'.

    pre: isinstance(numbers, list)
    pre: isinstance(delimeter, int)
    pre: all(isinstance(x, int) for x in numbers)
    post: isinstance(__return__, list)
    post: all(isinstance(x, int) for x in __return__)
    post: len(__return__) == max(0, 2 * len(numbers) - 1)
    post: __return__ == [numbers[i // 2] if i % 2 == 0 else delimeter for i in range(max(0, 2 * len(numbers) - 1))]

    >>> intersperse([], 4)
    []
    >>> intersperse([1, 2, 3], 4)
    [1, 4, 2, 4, 3]
    """
    result: List[int] = []
    for i, number in enumerate(numbers):
        if i > 0:
            result.append(delimeter)
        result.append(number)
    return result
