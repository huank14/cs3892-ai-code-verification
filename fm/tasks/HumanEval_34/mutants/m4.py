# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/34 (Zoey): repeated values removed entirely


def unique(l: list):
    """Return sorted unique elements in a list
    >>> unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    [0, 2, 3, 5, 9, 123]
    """
    return sorted(x for x in l if l.count(x) == 1)
