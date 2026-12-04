from typing import Final, FrozenSet

VOWELS: Final[FrozenSet[str]] = frozenset("aeiouAEIOU")


def remove_vowels(text: str) -> str:
    r"""
    Return *text* with all ASCII vowels removed.

    Vowels are the characters in ``aeiouAEIOU``.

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

    pre: isinstance(text, str)
    post: isinstance(__return__, str)
    post: __return__ == ''.join(c for c in text if c not in 'aeiouAEIOU')
    """
    return ''.join(c for c in text if c not in VOWELS)
