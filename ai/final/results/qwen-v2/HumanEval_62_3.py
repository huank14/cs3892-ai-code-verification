from typing import List


def derivative(xs: list) -> List:
    """
    xs represent coefficients of a polynomial.
    xs[0] + xs[1] * x + xs[2] * x^2 + ....
    Return derivative of this polynomial in the same form.

    >>> derivative([3, 1, 2, 4, 5])
    [1, 4, 12, 20]
    >>> derivative([1, 2, 3])
    [2, 6]

    pre: isinstance(xs, list)
    post: len(__return__) == len(xs) - 1
    post: all(__return__[i] == xs[i + 1] * (i + 1) for i in range(len(__return__)))
    """
    if len(xs) <= 1:
        return []
    return [xs[i + 1] * (i + 1) for i in range(len(xs) - 1)]
