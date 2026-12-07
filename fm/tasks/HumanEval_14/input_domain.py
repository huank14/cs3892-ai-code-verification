"""Legal input domain of HumanEval/14 (rules and rationale: input_domain.md)."""


def in_domain(string) -> bool:
    return isinstance(string, str)
