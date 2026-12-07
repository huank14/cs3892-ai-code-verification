"""Legal input domain of HumanEval/120 (rules and rationale: input_domain.md)."""


def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def in_domain(arr, k) -> bool:
    return isinstance(arr, list) and 1 <= len(arr) <= 1000 and all(_spec_int(x) and -1000 <= x <= 1000 for x in arr) and _spec_int(k) and 0 <= k <= len(arr)
