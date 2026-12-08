def _spec_ascii(s) -> bool:
    return isinstance(s, str) and s.isascii()


def remove_vowels(text: str) -> str:
    """Remove ASCII vowels in either case, keeping other characters in order.

    pre: _spec_ascii(text)
    post: isinstance(__return__, str) and __return__ == ''.join(ch for ch in text if ch not in 'aeiouAEIOU')
    """
    raise NotImplementedError
