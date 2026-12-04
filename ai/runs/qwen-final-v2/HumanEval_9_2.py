from typing import List, Tuple


def rolling_max(numbers: List[int]) -> List[int]:
    """From a given list of integers, generate a list of rolling maximum element found until given moment in the sequence.

    >>> rolling_max([1, 2, 3, 2, 3, 4, 2])
    [1, 2, 3, 3, 3, 4, 4]

    pre: isinstance(numbers, list) and all(isinstance(x, int) for x in numbers)
    post: isinstance(__return__, list)
    post: len(__return__) == len(numbers)
    post: all(isinstance(x, int) for x in __return__)
    post: all(__return__[i] == max(numbers[:i + 1]) for i in range(len(numbers))) if len(numbers) > 0 else len(__return__) == 0
    """
    result: List[int] = []
    if not numbers:
        return result
    current_max = numbers[0]
    result.append(current_max)
    for i in range(1, len(numbers)):
        if numbers[i] > current_max:
            current_max = numbers[i]
        result.append(current_max)
    return result
