# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/57 (Zoey): only the first and last elements compared


def monotonic(l: list):
    """Return True is list elements are monotonically increasing or decreasing.
    >>> monotonic([1, 2, 4, 20])
    True
    >>> monotonic([1, 20, 4, 10])
    False
    >>> monotonic([4, 1, 0, -10])
    True
    """
    if l[0] <= l[-1] or l[0] >= l[-1]:
        return True
    return False
