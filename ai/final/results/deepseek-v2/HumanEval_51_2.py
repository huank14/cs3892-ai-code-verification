from __future__ import annotations

_VOWELS = "aeiou"


def _is_vowel(ch: str) -> bool:
    return ch.lower() in _VOWELS


def remove_vowels(text: str) -> str:
    """
    Return a copy of *text* with all ASCII vowels removed, case-insensitively.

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
    post: __return__ == "".join(ch for ch in text if not _is_vowel(ch))
    """
    return "".join(ch for ch in text if not _is_vowel(ch))
