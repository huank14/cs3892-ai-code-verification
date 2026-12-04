from typing import List


def concatenate(strings: List[str]) -> str:
    """Concatenate list of strings into a single string.

    pre: isinstance(strings, list)
    pre: all(isinstance(s, str) for s in strings)
    post: isinstance(__return__, str)
    post: __return__ == "".join(strings)

    >>> concatenate([])
    ''
    >>> concatenate(['a', 'b', 'c'])
    'abc'
    """
    return "".join(strings)
