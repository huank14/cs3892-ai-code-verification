from typing import List


def derivative(xs: List[float]) -> List[float]:
    """
    Compute the derivative of a polynomial given its coefficients.

    Args:
        xs: A list of coefficients where xs[i] is the coefficient of x^i.

    Returns:
        A list of coefficients representing the derivative polynomial.
        For xs = [a0, a1, a2, ..., an], the derivative has coefficients
        [a1, 2*a2, 3*a3, ..., n*an].

    pre: isinstance(xs, list)
    post: isinstance(__return__, list)
    post: (len(xs) == 0) or (__return__ == [ (i + 1) * xs[i + 1] for i in range(len(xs) - 1) ])
    post: (len(xs) == 0) or (len(__return__) == len(xs) - 1)
    """
    if len(xs) <= 1:
        return []
    return [(i + 1) * xs[i + 1] for i in range(len(xs) - 1)]
