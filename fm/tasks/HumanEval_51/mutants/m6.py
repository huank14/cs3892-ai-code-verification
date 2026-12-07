# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m6 of HumanEval/51 (Zoey): first character always dropped


def remove_vowels(text):
    """
    remove_vowels is a function that takes string and returns string without vowels.
    >>> remove_vowels('')
    ''
    >>> remove_vowels("abcdef\nghijklm")
    'bcdf\nghjklm'
    >>> remove_vowels('abcdef')
    'bcdf'
    >>> remove_vowels('aaaaa')
    ''
    >>> remove_vowels('aaBAA')
    'B'
    >>> remove_vowels('zbcd')
    'zbcd'
    """
    return "".join([s for s in text[1:] if s.lower() not in ["a", "e", "i", "o", "u"]])
