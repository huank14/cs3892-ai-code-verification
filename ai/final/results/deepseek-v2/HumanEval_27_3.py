from __future__ import annotations

def flip_case(string: str) -> str:
    """For a given string, flip lowercase characters to uppercase and uppercase to lowercase.
    >>> flip_case('Hello')
    'hELLO'

    pre: isinstance(string, str)
    post: isinstance(__return__, str)
    post: len(__return__) == len(string)
    post: __return__ == string.swapcase()
    """
    return string.swapcase()
