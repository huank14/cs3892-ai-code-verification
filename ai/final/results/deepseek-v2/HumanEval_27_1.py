def flip_case(string: str) -> str:
    """For a given string, flip lowercase characters to uppercase and uppercase to lowercase.

    pre: isinstance(string, str)
    post: isinstance(__return__, str)
    post: len(__return__) == len(string)
    post: __return__ == ''.join(c.upper() if c.islower() else c.lower() if c.isupper() else c for c in string)

    >>> flip_case('Hello')
    'hELLO'
    """
    return ''.join(
        c.upper() if c.islower() else c.lower() if c.isupper() else c
        for c in string
    )
