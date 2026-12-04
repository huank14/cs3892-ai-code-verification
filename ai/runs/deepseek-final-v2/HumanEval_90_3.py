from typing import List, Optional


def next_smallest(lst: List[int]) -> Optional[int]:
    """
    Return the second smallest distinct integer in a list of integers.

    pre: isinstance(lst, list) and all(isinstance(x, int) for x in lst)
    post: __return__ == (None if len(set(lst)) < 2 else sorted(set(lst))[1])
    """
    unique_values = sorted(set(lst))
    if len(unique_values) < 2:
        return None
    return unique_values[1]
