# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m2 of HumanEval/58 (Zoey): result in the order of l1, not sorted


def common(l1: list, l2: list):
    """Return sorted unique common elements for two lists.
    >>> common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121])
    [1, 5, 653]
    >>> common([5, 3, 2, 8], [3, 2])
    [2, 3]

    """
    return [e for e in dict.fromkeys(l1) if e in l2]
