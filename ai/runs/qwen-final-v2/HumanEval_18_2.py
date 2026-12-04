def how_many_times(string: str, substring: str) -> int:
    """
    Find how many times a given substring can be found in the original string,
    counting overlapping occurrences.

    pre: isinstance(string, str)
    pre: isinstance(substring, str)
    pre: len(substring) >= 0
    post: isinstance(__return__, int)
    post: __return__ >= 0
    post: (len(substring) == 0 or len(string) < len(substring)) == (__return__ == 0)
    post: __return__ <= len(string) if len(substring) >= 1 else 0
    post: all(
        (substring in string[i : i + len(substring)]) or (substring not in string[i : i + len(substring)])
        for i in range(max(len(string) - len(substring) + 1, 0))
    ) if len(substring) > 0 else True
    post: (
        sum(
            1 for i in range(max(len(string) - len(substring) + 1, 0))
            if string[i : i + len(substring)] == substring
        )
        if len(substring) > 0 else 0
    ) == __return__
    """
    if len(substring) == 0:
        return 0
    count = 0
    start = 0
    while start <= len(string) - len(substring):
        idx = string.find(substring, start)
        if idx == -1:
            break
        count += 1
        start = idx + 1
    return count
