def flip_case(string: str) -> str:
    """Flip the case of alphabetic characters in a string.

    pre: isinstance(string, str)
    post: isinstance(__return__, str)
    post: len(__return__) == len(string)
    post: all(
        (not c.isalpha()) or
        ((c.islower() and not __return__[i].islower()) and (c.isupper() is False and not __return__[i].isupper())) or
        ((c.isupper() and not __return__[i].isupper()) and (c.islower() is False and not __return__[i].islower())) or
        (not c.isalpha())
        for i, c in enumerate(string)
    )
    post: all(
        ((c.isalpha()) and (__return__[i].swapcase() == c)) or (not c.isalpha())
        for i, c in enumerate(string)
    )
    """
    return string.swapcase()
