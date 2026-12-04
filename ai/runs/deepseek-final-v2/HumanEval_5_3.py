from typing import List


def intersperse(numbers: List[int], delimeter: int) -> List[int]:
    """Insert a number 'delimeter' between every two consecutive elements of input list `numbers`.

    >>> intersperse([], 4)
    []
    >>> intersperse([1, 2, 3], 4)
    [1, 4, 2, 4, 3]

    pre: isinstance(numbers, list) and all(isinstance(x, int) for x in numbers) and isinstance(delimeter, int)
    post: __return__ == [numbers[i // 2] if i % 2 == 0 else delimeter for i in range(max(0, 2 * len(numbers) - 1))]
    """
    result: List[int] = []
    for index, number in enumerate(numbers):
        if index > 0:
            result.append(delimeter)
        result.append(number)
    return result
