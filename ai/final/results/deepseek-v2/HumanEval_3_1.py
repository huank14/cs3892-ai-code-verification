from typing import List


def below_zero(operations: List[int]) -> bool:
    """Detect whether the running balance ever falls below zero.

    >>> below_zero([1, 2, 3])
    False
    >>> below_zero([1, 2, -4, 5])
    True

    pre: isinstance(operations, list) and all(isinstance(op, int) for op in operations)
    post: isinstance(__return__, bool)
    post: __return__ == any(sum(operations[:i]) < 0 for i in range(1, len(operations) + 1))
    """
    balance = 0
    for operation in operations:
        balance += operation
        if balance < 0:
            return True
    return False
