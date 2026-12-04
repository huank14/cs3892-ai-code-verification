def same_chars(s0: str, s1: str) -> bool:
    """
    Check if two words have the same characters.

    Args:
        s0: First string.
        s1: Second string.

    Returns:
        True if both strings contain exactly the same set of characters, False otherwise.

    pre: isinstance(s0, str)
    pre: isinstance(s1, str)
    post: isinstance(__return__, bool)
    post: __return__ == (set(s0) == set(s1))
    """
    return set(s0) == set(s1)
