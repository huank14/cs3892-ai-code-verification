def count_distinct_characters(string: str) -> int:
    """
    Given a string, count the number of distinct characters regardless of case.

    pre: isinstance(string, str)
    post: isinstance(__return__, int)
    post: __return__ == len(set(string.lower()))
    post: __return__ >= 0
    post: (__return__ == 0) == (len(string) == 0)
    post: __return__ <= len(string)
    """
    return len(set(string.lower()))
