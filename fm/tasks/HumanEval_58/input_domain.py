"""Legal input domain of HumanEval/58 (rules and rationale: input_domain.md)."""


def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def in_domain(l1, l2) -> bool:
    return isinstance(l1, list) and isinstance(l2, list) and all(_spec_int(x) for x in l1 + l2)
