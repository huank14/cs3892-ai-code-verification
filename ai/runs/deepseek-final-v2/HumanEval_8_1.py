from typing import List, Tuple


def _product(numbers: List[int]) -> int:
    result = 1
    for number in numbers:
        result *= number
    return result


def sum_product(numbers: List[int]) -> Tuple[int, int]:
    """Return a tuple of the sum and product of all integers in ``numbers``.

    pre: isinstance(numbers, list)
    pre: all(isinstance(x, int) for x in numbers)
    post: isinstance(__return__, tuple)
    post: len(__return__) == 2
    post: all(isinstance(v, int) for v in __return__)
    post: __return__[0] == sum(numbers)
    post: __return__[1] == _product(numbers)

    >>> sum_product([])
    (0, 1)
    >>> sum_product([1, 2, 3, 4])
    (10, 24)
    """
    total = 0
    product = 1
    for number in numbers:
        total += number
        product *= number
    return total, product
