# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m6 of HumanEval/47 (Zoey): mean instead of median for odd lengths


def median(l: list):
    """Return median of elements in the list l.
    >>> median([3, 1, 2, 4, 5])
    3
    >>> median([-10, 4, 6, 1000, 10, 20])
    15.0
    """
    l = sorted(l)
    if len(l) % 2 == 1:
        return sum(l) / len(l)
    else:
        return (l[len(l) // 2 - 1] + l[len(l) // 2]) / 2.0
