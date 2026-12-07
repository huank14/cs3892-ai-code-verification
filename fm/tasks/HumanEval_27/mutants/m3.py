# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/27 (Zoey): only lower-case letters flipped


def flip_case(string: str) -> str:
    """ For a given string, flip lowercase characters to uppercase and uppercase to lowercase.
    >>> flip_case('Hello')
    'hELLO'
    """
    return ''.join(c.upper() if c.islower() else c for c in string)
