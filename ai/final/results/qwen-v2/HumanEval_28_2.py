from typing import List


def concatenate(strings: List[str]) -> str:
    """Concatenate list of strings into a single string

    pre: isinstance(strings, list) and all(isinstance(s, str) for s in strings)
    post: __return__ == "".join(strings)
    post: all(s in __return__ for s in strings if len(s) > 0)
    post: len(__return__) == sum(len(s) for s in strings)
    >>> concatenate([])
    ''
    >>> concatenate(['a', 'b', 'c'])
    'abc'
    """
    return "".join(strings)
