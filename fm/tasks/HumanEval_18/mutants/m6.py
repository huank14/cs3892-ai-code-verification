# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m6 of HumanEval/18 (Zoey): counts characters of string that occur in substring


def how_many_times(string: str, substring: str) -> int:
    """ Find how many times a given substring can be found in the original string. Count overlaping cases.
    >>> how_many_times('', 'a')
    0
    >>> how_many_times('aaa', 'a')
    3
    >>> how_many_times('aaaa', 'aa')
    3
    """
    return sum(c in substring for c in string)
