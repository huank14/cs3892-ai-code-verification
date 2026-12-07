"""Legal input domain of HumanEval/68 (rules and rationale: input_domain.md)."""


def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def in_domain(arr) -> bool:
    return isinstance(arr, list) and len(arr) <= 10000 and all(_spec_int(x) and x >= 0 for x in arr)
