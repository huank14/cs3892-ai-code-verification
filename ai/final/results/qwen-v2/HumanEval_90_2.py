from typing import List, Optional


def next_smallest(lst: List[int]) -> Optional[int]:
    """
    You are given a list of integers.
    Write a function next_smallest() that returns the 2nd smallest element of the list.
    Return None if there is no such element.

    next_smallest([1, 2, 3, 4, 5]) == 2
    next_smallest([5, 1, 4, 3, 2]) == 2
    next_smallest([]) == None
    next_smallest([1, 1]) == None

    pre: isinstance(lst, list) and all(isinstance(x, int) for x in lst)
    post: __return__ is None or isinstance(__return__, int)
    post: (
        (len(lst) < 2 or len(set(lst)) < 2)
        if __return__ is None
        else (
            min(lst) < __return__
            and __return__ in lst
            and all(not (min(lst) < x < __return__) for x in lst)
        )
    )
    """
    if len(lst) < 2:
        return None
    unique = sorted(set(lst))
    if len(unique) < 2:
        return None
    return unique[1]
