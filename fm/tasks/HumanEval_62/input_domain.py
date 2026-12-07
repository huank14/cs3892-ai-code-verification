"""Legal input domain of HumanEval/62 (rules and rationale: input_domain.md)."""


def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def in_domain(xs) -> bool:
    return isinstance(xs, list) and all(_spec_int(x) for x in xs)
