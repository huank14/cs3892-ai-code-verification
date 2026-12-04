from typing import Any


def flip_case(string: str) -> str:
    """For a given string, flip lowercase characters to uppercase and uppercase to lowercase.

    >>> flip_case('Hello')
    'hELLO'

    pre:
        isinstance(string, str)
    post:
        isinstance(__return__, str)
        len(__return__) == len(string)
        __return__ == string.swapcase()
        all(((c.islower() and __return__[i].isupper()) or (c.isupper() and __return__[i].islower()) or (not c.islower() and not c.isupper() and __return__[i] == c)) for i, c in enumerate(string))
    """
    result: list[str] = []
    for c in string:
        if c.islower():
            result.append(c.upper())
        elif c.isupper():
            result.append(c.lower())
        else:
            result.append(c)
    return "".join(result)
