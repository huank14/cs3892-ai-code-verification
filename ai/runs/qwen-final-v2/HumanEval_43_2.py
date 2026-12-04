from typing import List


def pairs_sum_to_zero(l: List[int]) -> bool:
    """
    pairs_sum_to_zero takes a list of integers as an input.
    it returns True if there are two distinct elements in the list that
    sum to zero, and False otherwise.

    pre:
    isinstance(l, list) and all(isinstance(x, int) for x in l)

    post:
    isinstance(__return__, bool)
    __return__ == (len(l) < 2 or not any(l[i] + l[j] == 0 for i in range(len(l)) for j in range(i + 1, len(l))))
    """
    seen = set()
    for x in l:
        if -x in seen:
            return True
        seen.add(x)
    return False
