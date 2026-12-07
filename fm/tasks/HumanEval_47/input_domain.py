"""Legal input domain of HumanEval/47 (rules and rationale: input_domain.md)."""


def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def in_domain(l) -> bool:
    return isinstance(l, list) and len(l) > 0 and all(_spec_int(x) for x in l)
