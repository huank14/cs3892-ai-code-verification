"""Legal input domain of HumanEval/54 (rules and rationale: input_domain.md)."""


def in_domain(s0, s1) -> bool:
    return isinstance(s0, str) and isinstance(s1, str)
