def all_prefixes(string: str) -> list[str]:
    """Return all nonempty prefixes from shortest to longest.

    pre: isinstance(string, str)
    post: isinstance(__return__, list) and all(isinstance(s, str) for s in __return__) and __return__ == [string[:end] for end in range(1, len(string) + 1)]
    """
    raise NotImplementedError
