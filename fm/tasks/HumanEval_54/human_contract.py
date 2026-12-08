def same_chars(s0: str, s1: str) -> bool:
    """Compare case-sensitive sets of characters, ignoring repetition.

    pre: isinstance(s0, str) and isinstance(s1, str)
    post: isinstance(__return__, bool) and __return__ == (all(ch in s1 for ch in s0) and all(ch in s0 for ch in s1))
    """
    raise NotImplementedError
