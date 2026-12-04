from __future__ import annotations


def flip_case(string: str) -> str:
    """Flip lowercase characters to uppercase and uppercase to lowercase.

    pre: isinstance(string, str)
    post: isinstance(__return__, str)
    post: __return__ == ''.join(ch.swapcase() for ch in string)

    >>> flip_case('Hello')
    'hELLO'
    """
    return string.swapcase()
