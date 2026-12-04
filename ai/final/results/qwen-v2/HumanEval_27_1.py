def flip_case(string: str) -> str:
    """Flip lowercase characters to uppercase and uppercase to lowercase.

    pre: isinstance(string, str)
    post: isinstance(__return__, str)
    post: len(__return__) == len(string)
    post: all(
        (not c.isalpha()) or (c.swapcase() == __return__[i])
        for i, c in enumerate(string)
    )
    post: all(
        c.swapcase() == __return__[i] for i, c in enumerate(string)
    )
    """
    result = []
    for c in string:
        if c.islower():
            result.append(c.upper())
        elif c.isupper():
            result.append(c.lower())
        else:
            result.append(c)
    return ''.join(result)
