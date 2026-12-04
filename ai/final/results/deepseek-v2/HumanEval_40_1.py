from typing import List


def triples_sum_to_zero(l: List[int]) -> bool:
    """
    Return True if there are three distinct indices in `l` whose values sum to zero.

    :pre: isinstance(l, list) and all(isinstance(x, int) for x in l)
    :post: isinstance(__return__, bool)
    :post: __return__ == any(l[i] + l[j] + l[k] == 0 for i in range(len(l)) for j in range(i + 1, len(l)) for k in range(j + 1, len(l)))
    """
    n = len(l)
    for i in range(n - 2):
        seen = set()
        ai = l[i]
        for j in range(i + 1, n):
            if -ai - l[j] in seen:
                return True
            seen.add(l[j])
    return False
