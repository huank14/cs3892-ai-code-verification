from typing import List


def maximum(arr: List[int], k: int) -> List[int]:
    """Return a sorted list of length k containing the maximum k numbers in arr.

    pre: isinstance(arr, list)
    pre: all(isinstance(x, int) for x in arr)
    pre: 1 <= len(arr) <= 1000
    pre: all(-1000 <= x <= 1000 for x in arr)
    pre: isinstance(k, int) and 0 <= k <= len(arr)
    post: __return__ == sorted(arr)[len(arr) - k:]
    post: len(__return__) == k
    post: all(__return__[i] <= __return__[i + 1] for i in range(len(__return__) - 1))
    """
    return sorted(arr)[len(arr) - k:]
