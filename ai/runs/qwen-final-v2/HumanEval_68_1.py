from typing import List

def pluck(arr: List[int]) -> List[int]:
    """
    Given an array representing a branch of a tree with non-negative integer nodes,
    pluck the node with the smallest even value. If multiple nodes share that value,
    return the one with the smallest index.

    >>> pluck([4, 2, 3])
    [2, 1]
    >>> pluck([1, 2, 3])
    [2, 1]
    >>> pluck([])
    []
    >>> pluck([5, 0, 3, 0, 4, 2])
    [0, 1]

    pre: all(isinstance(x, int) and x >= 0 for x in arr)
    post: (len(__return__) == 2 and all(isinstance(v, int) and v >= 0 for v in __return__)
          and 0 <= __return__[1] < len(arr)
          and __return__[0] == arr[__return__[1]]
          and __return__[0] % 2 == 0
          and all(arr[i] % 2 != 0 or (arr[i] > __return__[0] or (arr[i] == __return__[0] and i > __return__[1]))
                  for i in range(len(arr))))
           or (len(__return__) == 0 and all(arr[i] % 2 != 0 for i in range(len(arr))))
    """
    best_val = None
    best_idx = None
    for i, val in enumerate(arr):
        if val % 2 == 0:
            if best_val is None or val < best_val:
                best_val = val
                best_idx = i
    if best_val is None:
        return []
    return [best_val, best_idx]
