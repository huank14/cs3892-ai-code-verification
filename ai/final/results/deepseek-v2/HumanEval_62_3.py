from __future__ import annotations


def derivative(xs: list) -> list:
    """Return the derivative of a polynomial represented by coefficients.

    The polynomial is:
        xs[0] + xs[1] * x + xs[2] * x**2 + ...

    pre: isinstance(xs, list)
    post: isinstance(__return__, list)
    post: __return__ == [xs[i] * i for i in range(1, len(xs))]
    """
    return [xs[i] * i for i in range(1, len(xs))]
