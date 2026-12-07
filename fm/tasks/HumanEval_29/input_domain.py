"""Legal input domain of HumanEval/29 (rules and rationale: input_domain.md)."""


def in_domain(strings, prefix) -> bool:
    return isinstance(strings, list) and all(isinstance(s, str) for s in strings) and isinstance(prefix, str)
