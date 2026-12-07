# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/58 (Zoey): only equal positions compared


def common(l1: list, l2: list):
    """Return sorted unique common elements for two lists.
    >>> common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121])
    [1, 5, 653]
    >>> common([5, 3, 2, 8], [3, 2])
    [2, 3]

    """
    ret = set()
    for e1, e2 in zip(l1, l2):
        if e1 == e2:
            ret.add(e1)
    return sorted(list(ret))
