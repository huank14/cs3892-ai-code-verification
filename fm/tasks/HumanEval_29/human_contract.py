def filter_by_prefix(strings: list[str], prefix: str) -> list[str]:
    """Keep each input string starting with the case-sensitive prefix.

    pre: isinstance(strings, list) and all((isinstance(s, str) for s in strings)) and isinstance(prefix, str)
    post: isinstance(__return__, list) and all(isinstance(s, str) for s in __return__) and __return__ == [s for s in __old__.strings if s.startswith(prefix)]
    """
    raise NotImplementedError
