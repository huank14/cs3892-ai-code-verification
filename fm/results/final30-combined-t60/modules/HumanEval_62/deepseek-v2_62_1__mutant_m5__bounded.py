# Composed by fm/pipeline. contract=deepseek-v2_62_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_62_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_62/mutants/m5.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(xs) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/62 (Zoey): each exponent multiplied with the previous coefficient


def derivative(xs: List[int]) -> List[int]:
    """Return the coefficients of the derivative of the polynomial represented by xs.

    xs[0] + xs[1] * x + xs[2] * x^2 + ...

    >>> derivative([3, 1, 2, 4, 5])
    [1, 4, 12, 20]
    >>> derivative([1, 2, 3])
    [2, 6]

    pre: len(xs) <= 4
    pre: isinstance(xs, list)
    post: isinstance(__return__, list)
    post: len(__return__) == max(len(xs) - 1, 0)
    post: all(__return__[i] == (i + 1) * xs[i + 1] for i in range(len(__return__)))
    """
    return [(i * xs[i - 1]) for i in range(1, len(xs))]
