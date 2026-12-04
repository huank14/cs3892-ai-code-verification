from typing import List, Optional


def next_smallest(lst: List[int]) -> Optional[int]:
    """
    pre: isinstance(lst, list)
    pre: all(isinstance(x, int) for x in lst)
    post: __return__ is None if len(set(lst)) < 2 else True
    post: __return__ is not None if __return__ is not None else True
    post: __return__ is None if len(set(lst)) < 2 else isinstance(__return__, int)
    post: __return__ is None if len(set(lst)) < 2 else (
        min(lst) < __return__ and all(x == min(lst) or x >= __return__ for x in lst) and 
        any(x == __return__ for x in lst) and all(x >= __return__ for x in lst if x != min(lst))
    )
    post: __return__ is None if len(set(lst)) < 2 else (
        all(x >= __return__ for x in lst) and 
        sum(1 for x in lst if x == __return__) >= 1 and 
        all(x > min(lst) or x == __return__ for x in lst) and
        all(x >= __return__ for x in lst if x != min(lst)) and
        min([x for x in lst if x != min(lst)]) == __return__
    )
    """
    if not lst:
        return None
    unique = list(set(lst))
    if len(unique) < 2:
        return None
    unique.sort()
    return unique[1]
