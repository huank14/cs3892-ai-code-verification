from typing import List


def _is_balanced(group: str) -> bool:
    """Return True if group is a balanced parentheses sequence."""
    depth = 0
    for ch in group:
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
            if depth < 0:
                return False
    return depth == 0


def _max_nesting_depth(group: str) -> int:
    """Return the maximum nesting depth of a balanced parentheses group."""
    depth = 0
    maximum = 0
    for ch in group:
        if ch == '(':
            depth += 1
            if depth > maximum:
                maximum = depth
        elif ch == ')':
            depth -= 1
    return maximum


def parse_nested_parens(paren_string: str) -> List[int]:
    """Return the deepest nesting level for each space-separated parentheses group.

    >>> parse_nested_parens('(()()) ((())) () ((())()())')
    [2, 3, 1, 3]

    pre: isinstance(paren_string, str)
    pre: all(ch in '() ' for ch in paren_string)
    pre: all(_is_balanced(group) for group in paren_string.split())
    post: isinstance(__return__, list)
    post: all(isinstance(x, int) and x >= 0 for x in __return__)
    post: __return__ == [_max_nesting_depth(group) for group in paren_string.split()]
    """
    return [_max_nesting_depth(group) for group in paren_string.split()]
