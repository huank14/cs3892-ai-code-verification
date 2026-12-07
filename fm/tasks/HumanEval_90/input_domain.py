"""Legal input domain of HumanEval/90 (rules and rationale: input_domain.md)."""


def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def in_domain(lst) -> bool:
    return isinstance(lst, list) and all(_spec_int(x) for x in lst)
