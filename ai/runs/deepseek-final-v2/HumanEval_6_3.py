from typing import List


def _is_balanced_parens(s: str) -> bool:
    depth = 0
    for ch in s:
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
            if depth < 0:
                return False
        else:
            return False
    return depth == 0


def _max_depth(s: str) -> int:
    depth = 0
    max_depth = 0
    for ch in s:
        if ch == '(':
            depth += 1
            if depth > max_depth:
                max_depth = depth
        else:
            depth -= 1
    return max_depth


def parse_nested_parens(paren_string: str) -> List[int]:
    """Return the maximum nesting depth for each space-separated parenthesis group.

    pre: isinstance(paren_string, str)
    pre: all(_is_balanced_parens(group) for group in paren_string.split())
    post: isinstance(__return__, list)
    post: all(isinstance(x, int) for x in __return__)
    post: __return__ == [_max_depth(group) for group in paren_string.split()]

    >>> parse_nested_parens('(()()) ((())) () ((())()())')
    [2, 3, 1, 3]
    """
    return [_max_depth(group) for group in paren_string.split()]
