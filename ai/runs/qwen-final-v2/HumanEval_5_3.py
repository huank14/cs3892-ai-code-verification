from typing import List


def intersperse(numbers: List[int], delimeter: int) -> List[int]:
    """
    Insert a number 'delimeter' between every two consecutive elements of input list `numbers`.

    pre:
        isinstance(numbers, list)
        all(isinstance(x, int) for x in numbers)
        isinstance(delimeter, int)
    post:
        isinstance(__return__, list)
        all(isinstance(x, int) for x in __return__)
        (len(numbers) == 0) == (len(__return__) == 0)
        (len(__return__) == (len(numbers) * 2 - 1)) if (len(numbers) > 0) else (len(__return__) == 0)
        all(__return__[2 * i] == numbers[i] for i in range(len(numbers))) if (len(numbers) > 0) else True
        all(__return__[2 * i + 1] == delimeter for i in range(len(numbers) - 1)) if (len(numbers) > 1) else True
    """
    if len(numbers) == 0:
        return []
    result = []
    for i, num in enumerate(numbers):
        result.append(num)
        if i < len(numbers) - 1:
            result.append(delimeter)
    return result
