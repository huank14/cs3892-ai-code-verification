"""Legal input domain of HumanEval/16 (rules and rationale: input_domain.md)."""


def _spec_ascii(s) -> bool:
    return isinstance(s, str) and s.isascii()


def in_domain(string) -> bool:
    return _spec_ascii(string)
