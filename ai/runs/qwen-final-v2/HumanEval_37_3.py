from typing import Any


def sort_even(l: list) -> list:
    """This function takes a list l and returns a list l' such that
    l' is identical to l in the odd indices, while its values at the even indices are equal
    to the values of the even indices of l, but sorted.

    pre: isinstance(l, list)
    post: isinstance(__return__, list)
    post: len(__return__) == len(l)
    post: all(__return__[i] == l[i] for i in range(1, len(l), 2))
    post: [__return__[i] for i in range(0, len(l), 2)] == sorted(l[i] for i in range(0, len(l), 2))
    post: [__return__[i] for i in range(0, len(l), 2)] == sorted(l[i] for i in range(0, len(l), 2))

    >>> sort_even([1, 2, 3])
    [1, 2, 3]
    >>> sort_even([5, 6, 3, 4])
    [3, 6, 5, 4]
    """
    even_vals = [l[i] for i in range(0, len(l), 2)]
    even_sorted = sorted(even_vals)
    result = l[:]
    idx = 0
    for i in range(0, len(result), 2):
        result[i] = even_sorted[idx]
        idx += 1
    return result
