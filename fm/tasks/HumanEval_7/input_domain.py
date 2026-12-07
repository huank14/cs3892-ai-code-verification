"""Legal input domain of HumanEval/7 (rules and rationale: input_domain.md)."""


def in_domain(strings, substring) -> bool:
    return isinstance(strings, list) and all(isinstance(s, str) for s in strings) and isinstance(substring, str)
