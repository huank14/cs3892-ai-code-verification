from typing import List, Tuple
import math


def sum_product(numbers: List[int]) -> Tuple[int, int]:
    """Return the sum and product of a list of integers.

    pre: isinstance(numbers, list) and all(isinstance(n, int) for n in numbers)
    post: isinstance(__return__, tuple) and len(__return__) == 2
    post: __return__[0] == sum(numbers)
    post: __return__[1] == math.prod(numbers)

    >>> sum_product([])
    (0, 1)
    >>> sum_product([1, 2, 3, 4])
    (10, 24)
    """
    return sum(numbers), math.prod(numbers)
