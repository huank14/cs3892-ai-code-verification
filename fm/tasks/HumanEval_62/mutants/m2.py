# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m2 of HumanEval/62 (Zoey): exponent off by one ((i + 1) * x)


def derivative(xs: list):
    """ xs represent coefficients of a polynomial.
    xs[0] + xs[1] * x + xs[2] * x^2 + ....
     Return derivative of this polynomial in the same form.
    >>> derivative([3, 1, 2, 4, 5])
    [1, 4, 12, 20]
    >>> derivative([1, 2, 3])
    [2, 6]
    """
    return [((i + 1) * x) for i, x in enumerate(xs)][1:]
