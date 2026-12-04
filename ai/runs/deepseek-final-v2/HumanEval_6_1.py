from typing import List


def _is_balanced_group(group: str) -> bool:
    depth = 0
    for ch in group:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth < 0:
                return False
        else:
            return False
    return depth == 0


def _max_nesting_depth(group: str) -> int:
    depth = 0
    max_depth = 0
    for ch in group:
        if ch == "(":
            depth += 1
            if depth > max_depth:
                max_depth = depth
        else:
            depth -= 1
    return max_depth


def parse_nested_parens(paren_string: str) -> List[int]:
    """Return the deepest nesting level for each space-separated parenthesis group.

    >>> parse_nested_parens('(()()) ((())) () ((())()())')
    [2, 3, 1, 3]

    pre: isinstance(paren_string, str)
    pre: all(c in "() " for c in paren_string)
    pre: all(_is_balanced_group(g) for g in paren_string.split())
    post: isinstance(__return__, list)
    post: all(isinstance(x, int) for x in __return__)
    post: len(__return__) == len(paren_string.split())
    post: __return__ == [_max_nesting_depth(g) for g in paren_string.split()]
    """
    return [_max_nesting_depth(group) for group in paren_string.split()]
