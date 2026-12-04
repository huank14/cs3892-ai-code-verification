from typing import Final

_VOWELS: Final[str] = "aeiouAEIOU"


def remove_vowels(text: str) -> str:
    """
    Return text with all vowels (a, e, i, o, u in either case) removed.

    pre: isinstance(text, str)
    post: __return__ == ''.join(ch for ch in text if ch not in _VOWELS)
    post: all(ch not in _VOWELS for ch in __return__)
    """
    return ''.join(ch for ch in text if ch not in _VOWELS)
