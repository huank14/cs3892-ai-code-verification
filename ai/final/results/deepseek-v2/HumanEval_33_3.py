from typing import Any


def sort_third(l: list[Any]) -> list[Any]:
    """Return a list with values at indices divisible by three sorted.

    pre: isinstance(l, list)
    post: len(__return__) == len(l)
    post: all(__return__[i] == l[i] for i in range(len(l)) if i % 3 != 0)
    post: [__return__[i] for i in range(0, len(l), 3)] == sorted(l[i] for i in range(0, len(l), 3))
    """
    result = list(l)
    third_indices = range(0, len(l), 3)
    sorted_values = sorted(l[i] for i in third_indices)
    for index, value in zip(third_indices, sorted_values):
        result[index] = value
    return result
