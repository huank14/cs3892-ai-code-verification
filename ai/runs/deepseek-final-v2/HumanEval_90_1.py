from typing import List, Optional


def next_smallest(lst: List[int]) -> Optional[int]:
    """
    Return the second smallest distinct integer in lst, or None if it does not exist.

    pre: isinstance(lst, list)
    pre: all(isinstance(x, int) for x in lst)
    post: (__return__ is None) == (len(set(lst)) < 2)
    post: __return__ is None or __return__ in lst
    post: __return__ is None or len({x for x in lst if x < __return__}) == 1
    """
    unique = sorted(set(lst))
    if len(unique) < 2:
        return None
    return unique[1]
