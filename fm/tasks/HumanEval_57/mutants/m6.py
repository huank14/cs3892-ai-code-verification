# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m6 of HumanEval/57 (Zoey): duplicates removed before comparing (ties rejected)


def monotonic(l: list):
    """Return True is list elements are monotonically increasing or decreasing.
    >>> monotonic([1, 2, 4, 20])
    True
    >>> monotonic([1, 20, 4, 10])
    False
    >>> monotonic([4, 1, 0, -10])
    True
    """
    if l == sorted(set(l)) or l == sorted(set(l), reverse=True):
        return True
    return False
