from typing import List, Optional


def longest(strings: List[str]) -> Optional[str]:
    """
    pre:
        isinstance(strings, list) and all(isinstance(s, str) for s in strings)
    post:
        (len(strings) == 0) and (__return__ is None)
        (len(strings) > 0) and (isinstance(__return__, str)) and (__return__ in strings) and (all(len(s) <= len(__return__) for s in strings)) and (strings.index(__return__) == min((i for i in range(len(strings)) if len(strings[i]) == len(__return__))))
    """
    if not strings:
        return None
    best_index = 0
    for i in range(1, len(strings)):
        if len(strings[i]) > len(strings[best_index]):
            best_index = i
    return strings[best_index]
