def same_chars(s0: str, s1: str) -> bool:
    """
    Check if two words have the same characters.

    pre: isinstance(s0, str)
    pre: isinstance(s1, str)
    post: isinstance(__return__, bool)
    post: __return__ == (set(s0) == set(s1))
    """
    return set(s0) == set(s1)
