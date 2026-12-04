def remove_vowels(text: str) -> str:
    """
    remove_vowels is a function that takes string and returns string without vowels.

    pre:
    isinstance(text, str)

    post:
    all((c in "aeiouAEIOU") == False for c in __return__)
    len(__return__) == sum(1 for c in text if c not in "aeiouAEIOU")
    __return__ == ''.join(c for c in text if c not in "aeiouAEIOU")

    >>> remove_vowels('')
    ''
    >>> remove_vowels("abcdef\\nghijklm")
    'bcdf\\nghjklm'
    >>> remove_vowels('abcdef')
    'bcdf'
    >>> remove_vowels('aaaaa')
    ''
    >>> remove_vowels('aaBAA')
    'B'
    >>> remove_vowels('zbcd')
    'zbcd'
    """
    return ''.join(c for c in text if c not in "aeiouAEIOU")
