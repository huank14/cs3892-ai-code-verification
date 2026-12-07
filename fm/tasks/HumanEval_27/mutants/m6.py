# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m6 of HumanEval/27 (Zoey): result reversed


def flip_case(string: str) -> str:
    """ For a given string, flip lowercase characters to uppercase and uppercase to lowercase.
    >>> flip_case('Hello')
    'hELLO'
    """
    return string.swapcase()[::-1]
