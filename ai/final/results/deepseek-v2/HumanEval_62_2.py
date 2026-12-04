from typing import Any, List


def derivative(xs: List[Any]) -> List[Any]:
    """Return the derivative of the polynomial represented by coefficients xs.

    The polynomial is xs[0] + xs[1] * x + xs[2] * x^2 + ...
    The result is returned as coefficients in the same form.

    pre: isinstance(xs, list)
    post: __return__ == [i * xs[i] for i in range(1, len(xs))]
    post: all(__return__[i] == (i + 1) * xs[i + 1] for i in range(len(xs) - 1))
    """
    return [i * xs[i] for i in range(1, len(xs))]
