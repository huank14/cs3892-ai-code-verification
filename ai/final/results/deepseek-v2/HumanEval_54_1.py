from __future__ import annotations


def same_chars(s0: str, s1: str) -> bool:
    """
    Return whether two strings contain exactly the same set of characters.

    pre: isinstance(s0, str) and isinstance(s1, str)
    post: isinstance(__return__, bool)
    post: __return__ == (set(s0) == set(s1))

    >>> same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc')
    True
    >>> same_chars('abcd', 'dddddddabc')
    True
    >>> same_chars('dddddddabc', 'abcd')
    True
    >>> same_chars('eabcd', 'dddddddabc')
    False
    >>> same_chars('abcd', 'dddddddabce')
    False
    >>> same_chars('eabcdzzzz', 'dddzzzzzzzddddabc')
    False
    """
    return set(s0) == set(s1)
