# Composed by fm/pipeline. contract=qwen-v2_62_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_62_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_62/mutants/m5.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(xs) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/62 (Zoey): each exponent multiplied with the previous coefficient


def derivative(xs: list) -> List:
    """
    xs represent coefficients of a polynomial.
    xs[0] + xs[1] * x + xs[2] * x^2 + ....
    Return derivative of this polynomial in the same form.

    >>> derivative([3, 1, 2, 4, 5])
    [1, 4, 12, 20]
    >>> derivative([1, 2, 3])
    [2, 6]

    pre: len(xs) <= 4
    pre: isinstance(xs, list)
    post: len(__return__) == len(xs) - 1
    post: all(__return__[i] == xs[i + 1] * (i + 1) for i in range(len(__return__)))
    """
    return [(i * xs[i - 1]) for i in range(1, len(xs))]
