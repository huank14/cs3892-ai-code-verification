from typing import List, Sequence


def maximum(arr: Sequence[int], k: int) -> List[int]:
    """
    Return a sorted list of the k largest elements in arr.

    pre: len(arr) >= 1 and len(arr) <= 1000
    pre: all(isinstance(x, int) and -1000 <= x <= 1000 for x in arr)
    pre: isinstance(k, int) and 0 <= k <= len(arr)
    post: isinstance(__return__, list)
    post: len(__return__) == k
    post: __return__ == sorted(arr)[len(arr) - k:]
    """
    return sorted(arr)[len(arr) - k:]
