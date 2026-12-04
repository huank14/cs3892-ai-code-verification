from typing import List


def pairs_sum_to_zero(l: List[int]) -> bool:
    """
    Return True if two distinct elements of l sum to zero, and False otherwise.

    pre: isinstance(l, list) and all(isinstance(x, int) for x in l)
    post: isinstance(__return__, bool)
    post: __return__ == any(l[i] + l[j] == 0 for i in range(len(l)) for j in range(i + 1, len(l)))
    """
    seen: set[int] = set()
    for x in l:
        if -x in seen:
            return True
        seen.add(x)
    return False
