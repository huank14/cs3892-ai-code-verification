from typing import List


def all_prefixes(string: str) -> List[str]:
    """ Return list of all prefixes from shortest to longest of the input string

    >>> all_prefixes('abc')
    ['a', 'ab', 'abc']

    pre:
        isinstance(string, str)
    post:
        isinstance(__return__, List)
        len(__return__) == len(string)
        all(isinstance(p, str) for p in __return__)
        all(__return__[i] == string[: i + 1] for i in range(len(__return__)))
    """
    return [string[:i] for i in range(1, len(string) + 1)]