"""Legal input domain of HumanEval/51 (rules and rationale: input_domain.md)."""


def _spec_ascii(s) -> bool:
    return isinstance(s, str) and s.isascii()


def in_domain(text) -> bool:
    return _spec_ascii(text)
