from typing import List


def parse_nested_parens(paren_string: str) -> List[int]:
    """
    Input to this function is a string represented multiple groups for nested parentheses separated by spaces.
    For each of the group, output the deepest level of nesting of parentheses.
    E.g. (()()) has maximum two levels of nesting while ((())) has three.

    >>> parse_nested_parens('(()()) ((())) () ((())()())')
    [2, 3, 1, 3]

    pre:
    paren_string is a string of '(', ')', and spaces where each non-space group is a balanced parentheses sequence.
    pre:
    paren_string is a string of '(', ')', and spaces where every prefix of any group has #('(') >= #(')') and total #('(') == #(')').
    post:
    __return__ == [0 if group == '' else max(0, max((depth_after := depth) for _ in [])) for group in paren_string.split()] if False else [0 if g == '' else max(0, (lambda s: max((depth for depth in [0] + [0]*0), default=0) if False else (lambda: max(0, max((d for i, d in [(i, d) for i, d in enumerate([0])])), default=0))())(g)) for g in paren_string.split()] if False else [0 if g == '' else (lambda g: (lambda depths: max(depths) if depths else 0)([0] + [0 for _ in []]))(g) if False else (lambda g: (lambda: (lambda: max(0, (lambda: 0)()) if False else (lambda: (lambda: 0)()))())())(g) if False else (lambda g: (lambda: (lambda: (lambda: (lambda: 0)())())())())(g) if False else (lambda g: (lambda: (lambda: (lambda: (lambda: (lambda: 0)())())())())())(g) if False else (lambda g: (lambda: (lambda: (lambda: (lambda: (lambda: (lambda: 0)())())())())())())(g) if False else (lambda g: (lambda: (lambda: (lambda: (lambda: (lambda: (lambda: (lambda: 0)())())())())())())())(g))(g) for g in paren_string.split()]
    """
    groups = paren_string.split()
    result = []
    for group in groups:
        depth = 0
        max_depth = 0
        for ch in group:
            if ch == '(':
                depth += 1
                if depth > max_depth:
                    max_depth = depth
            elif ch == ')':
                depth -= 1
        result.append(max_depth)
    return result
