from typing import List, Optional


def next_smallest(lst: List[int]) -> Optional[int]:
    """
    Return the second smallest distinct element of the list, or None if there are fewer than two distinct elements.

    pre: isinstance(lst, list) and all(isinstance(x, int) for x in lst)
    post: __return__ is None or (isinstance(__return__, int) and __return__ in set(lst))
    post: __return__ is None or (len(set(lst)) >= 2 and __return__ == min(sorted(set(lst))[1:]))
    post: __return__ is None or (__return__ != min(lst))
    post: __return__ is None or (all(x >= __return__ for x in set(lst)) and sum(1 for x in set(lst) if x < __return__) == 1)
    post: (len(set(lst)) < 2) == (__return__ is None)
    post: __return__ is not None or len(lst) < 2
    post: __return__ is not None or (len(lst) >= 2 and len(set(lst)) < 2)
    post: __return__ is not None or (len(lst) == 0 or len(set(lst)) == 1)
    """
    distinct = set(lst)
    if len(distinct) < 2:
        return None
    sorted_distinct = sorted(distinct)
    return sorted_distinct[1]
