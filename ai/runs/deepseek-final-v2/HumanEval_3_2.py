from typing import List


def below_zero(operations: List[int]) -> bool:
    """Return True iff the running balance becomes negative at any point.

    pre: isinstance(operations, list) and all(isinstance(op, int) for op in operations)
    post: isinstance(__return__, bool)
    post: __return__ == any(sum(operations[:i + 1]) < 0 for i in range(len(operations)))
    """
    balance = 0
    for operation in operations:
        balance += operation
        if balance < 0:
            return True
    return False
