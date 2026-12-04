from typing import List, Optional


def longest(strings: List[str]) -> Optional[str]:
    """Return the longest string, or the first one among ties.

    pre: isinstance(strings, list) and all(isinstance(s, str) for s in strings)
    post: (len(strings) == 0 and __return__ is None) or (len(strings) > 0 and __return__ in strings)
    post: len(strings) == 0 or (__return__ in strings and len(__return__) == max(len(s) for s in strings))
    post: len(strings) == 0 or (__return__ in strings and all(len(s) < len(__return__) for s in strings[:strings.index(__return__)]))
    """
    if not strings:
        return None
    return max(strings, key=len)
