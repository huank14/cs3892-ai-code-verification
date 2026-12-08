def _spec_ascii(s) -> bool:
    return isinstance(s, str) and s.isascii()


def count_distinct_characters(string: str) -> int:
    """Count distinct ASCII characters with letter case ignored.

    pre: _spec_ascii(string)
    post: isinstance(__return__, int) and not isinstance(__return__, bool) and __return__ == len(set(string.lower()))
    """
    raise NotImplementedError
