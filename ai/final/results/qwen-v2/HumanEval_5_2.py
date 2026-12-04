from typing import List


def intersperse(numbers: List[int], delimeter: int) -> List[int]:
    """
    Insert `delimeter` between every two consecutive elements of `numbers`.

    pre: isinstance(numbers, list) and all(isinstance(x, int) for x in numbers) and isinstance(delimeter, int)
    post: isinstance(__return__, list)
    post: len(__return__) == (0 if len(numbers) == 0 else 2 * len(numbers) - 1)
    post: (len(numbers) == 0) or (all(__return__[2 * i] == numbers[i] for i in range(len(numbers))))
    post: (len(numbers) <= 1) or (all(__return__[2 * i + 1] == delimeter for i in range(len(numbers) - 1)))
    """
    if not numbers:
        return []
    result: List[int] = [numbers[0]]
    for num in numbers[1:]:
        result.append(delimeter)
        result.append(num)
    return result
