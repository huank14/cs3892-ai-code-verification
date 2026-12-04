from typing import List


def maximum(arr: List[int], k: int) -> List[int]:
    """
    Return a sorted list of length k containing the maximum k numbers in arr.

    pre: isinstance(arr, list)
    pre: all(isinstance(x, int) for x in arr)
    pre: 1 <= len(arr) <= 1000
    pre: all(-1000 <= x <= 1000 for x in arr)
    pre: isinstance(k, int)
    pre: 0 <= k <= len(arr)
    post: len(__return__) == k
    post: __return__ == sorted(__return__)
    post: __return__ == sorted(arr)[len(arr) - k:]
    """
    return sorted(arr)[len(arr) - k:]
