from typing import List


def below_zero(operations: List[int]) -> bool:
    """ You're given a list of deposit and withdrawal operations on a bank account that starts with
    zero balance. Your task is to detect if at any point the balance of account fallls below zero, and
    at that point function should return True. Otherwise it should return False.
    >>> below_zero([1, 2, 3])
    False
    >>> below_zero([1, 2, -4, 5])
    True
    pre: isinstance(operations, list) and all(isinstance(x, int) for x in operations)
    post: isinstance(__return__, bool)
    post: __return__ == any(sum(operations[:i]) < 0 for i in range(1, len(operations) + 1)) if operations else False
    """
    balance = 0
    for op in operations:
        balance += op
        if balance < 0:
            return True
    return False
