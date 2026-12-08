def filter_by_substring(strings: list[str], substring: str) -> list[str]:
    """Keep each input string containing the case-sensitive substring.

    pre: isinstance(strings, list) and all((isinstance(s, str) for s in strings)) and isinstance(substring, str)
    post: isinstance(__return__, list) and all(isinstance(s, str) for s in __return__) and __return__ == [s for s in __old__.strings if substring in s]
    """
    raise NotImplementedError
