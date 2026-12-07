# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m2 of HumanEval/16 (Zoey): length counted instead of distinct characters


def count_distinct_characters(string: str) -> int:
    """ Given a string, find out how many distinct characters (regardless of case) does it consist of
    >>> count_distinct_characters('xyzXYZ')
    3
    >>> count_distinct_characters('Jerry')
    4
    """
    return len(string.lower())
