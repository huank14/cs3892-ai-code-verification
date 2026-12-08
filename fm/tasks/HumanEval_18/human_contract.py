def how_many_times(string: str, substring: str) -> int:
    """Count all starting positions, including overlapping matches.

    pre: isinstance(string, str) and isinstance(substring, str) and (len(substring) > 0)
    post: isinstance(__return__, int) and not isinstance(__return__, bool) and __return__ == sum(string[i:i + len(substring)] == substring for i in range(len(string) - len(substring) + 1))
    """
    raise NotImplementedError
