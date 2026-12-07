# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/18 (Zoey): scan advances by len(substring)


def how_many_times(string: str, substring: str) -> int:
    """ Find how many times a given substring can be found in the original string. Count overlaping cases.
    >>> how_many_times('', 'a')
    0
    >>> how_many_times('aaa', 'a')
    3
    >>> how_many_times('aaaa', 'aa')
    3
    """
    times = 0

    for i in range(0, len(string) - len(substring) + 1, len(substring)):
        if string[i:i+len(substring)] == substring:
            times += 1

    return times
