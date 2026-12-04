from typing import List, Optional


def next_smallest(lst: List[int]) -> Optional[int]:
    """
    Return the second smallest distinct element of the list, or None if it
    does not exist.

    pre: isinstance(lst, list)
    pre: all(isinstance(x, int) for x in lst)
    post: (__return__ is None) if len(set(lst)) < 2 else (__return__ == sorted(set(lst))[1])
    post: __return__ is None or __return__ in lst
    """
    unique = sorted(set(lst))
    if len(unique) < 2:
        return None
    return unique[1]
