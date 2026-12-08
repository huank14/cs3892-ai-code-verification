def _spec_ascii(s) -> bool:
    return isinstance(s, str) and s.isascii()


def _spec_flip(ch: str) -> str:
    if 'a' <= ch <= 'z':
        return ch.upper()
    if 'A' <= ch <= 'Z':
        return ch.lower()
    return ch


def flip_case(string: str) -> str:
    """Reverse the case of ASCII letters and preserve other characters.

    pre: _spec_ascii(string)
    post: isinstance(__return__, str) and len(__return__) == len(string) and all(out == _spec_flip(ch) for ch, out in zip(string, __return__))
    """
    raise NotImplementedError
