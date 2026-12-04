from typing import List


def below_zero(operations: List[int]) -> bool:
    """
    pre: all(isinstance(x, int) for x in operations)
    post: __return__ is True or __return__ is False
    post: (not __return__) == (all(sum(operations[:i + 1]) >= 0 for i in range(len(operations))))
    post: __return__ == (not all(sum(operations[:i + 1]) >= 0 for i in range(len(operations))))
    post: (len(operations) == 0) == (__return__ is False)
    post: (len(operations) > 0) and not __return__ == all(sum(operations[:i + 1]) >= 0 for i in range(len(operations)))
    post: (len(operations) > 0) and __return__ == any(sum(operations[:i + 1]) < 0 for i in range(len(operations)))
    """
    balance = 0
    for op in operations:
        balance += op
        if balance < 0:
            return True
    return False
