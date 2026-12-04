from typing import List


def all_prefixes(string: str) -> List[str]:
    """Return list of all prefixes from shortest to longest of the input string

    >>> all_prefixes('abc')
    ['a', 'ab', 'abc']
    >>> all_prefixes('')
    []

    pre: isinstance(string, str)
    post: len(__return__) == len(string)
    post: all(__return__[i] == string[: i + 1] for i in range(len(string)))
    post: isinstance(__return__, list) and all(isinstance(x, str) for x in __return__)
    """
    return [string[: i + 1] for i in range(len(string))]
