# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m2 of HumanEval/27 (Zoey): lower() instead of swapcase()


def flip_case(string: str) -> str:
    """ For a given string, flip lowercase characters to uppercase and uppercase to lowercase.
    >>> flip_case('Hello')
    'hELLO'
    """
    return string.lower()
