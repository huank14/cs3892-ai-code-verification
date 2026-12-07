"""Legal input domain of HumanEval/18 (rules and rationale: input_domain.md)."""


def in_domain(string, substring) -> bool:
    return isinstance(string, str) and isinstance(substring, str) and len(substring) > 0
