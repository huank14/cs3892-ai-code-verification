"""Legal input domain of HumanEval/87 (rules and rationale: input_domain.md)."""


def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def in_domain(lst, x) -> bool:
    return isinstance(lst, list) and all(isinstance(r, list) and all(_spec_int(v) for v in r) for r in lst) and _spec_int(x)
