# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/27 (Zoey): only the first character flipped


def flip_case(string: str) -> str:
    """ For a given string, flip lowercase characters to uppercase and uppercase to lowercase.
    >>> flip_case('Hello')
    'hELLO'
    """
    return string[:1].swapcase() + string[1:]
