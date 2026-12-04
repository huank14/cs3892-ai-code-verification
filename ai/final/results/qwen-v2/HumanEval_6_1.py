from typing import List


def parse_nested_parens(paren_string: str) -> List[int]:
    """
    pre: isinstance(paren_string, str)
    pre: (len(paren_string) == 0) or (all(c in "()" or c == " " for c in paren_string) and (paren_string.strip() != "" or len(paren_string) == 0))
    pre: (paren_string == "") or (all(c in "()" for c in paren_string.replace(" ", "")) and all(len(p) > 0 for p in paren_string.split()))
    pre: (paren_string == "") or (all(p.count("(") == p.count(")") for p in paren_string.split()))
    pre: (paren_string == "") or (all(_is_well_formed_group(p) for p in paren_string.split()))
    post: isinstance(__return__, list)
    post: all(isinstance(x, int) for x in __return__)
    post: len(__return__) == (0 if paren_string == "" else len(paren_string.split()))
    post: (paren_string == "") or (all(__return__[i] == _max_nesting(paren_string.split()[i]) for i in range(len(__return__))))
    """
    if paren_string == "":
        return []
    groups = paren_string.split()
    result: List[int] = []
    for g in groups:
        depth = 0
        max_depth = 0
        for ch in g:
            if ch == "(":
                depth += 1
                if depth > max_depth:
                    max_depth = depth
            elif ch == ")":
                depth -= 1
        result.append(max_depth)
    return result


def _is_well_formed_group(s: str) -> bool:
    depth = 0
    for ch in s:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth < 0:
                return False
    return depth == 0


def _max_nesting(g: str) -> int:
    depth = 0
    max_depth = 0
    for ch in g:
        if ch == "(":
            depth += 1
            if depth > max_depth:
                max_depth = depth
        elif ch == ")":
            depth -= 1
    return max_depth