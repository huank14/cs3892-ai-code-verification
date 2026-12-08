# Composed by fm/pipeline. contract=qwen-v2_62_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_62_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_62/mutants/m5.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(xs) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/62 (Zoey): each exponent multiplied with the previous coefficient


def derivative(xs: List[float]) -> List[float]:
    """
    Compute the derivative of a polynomial given its coefficients.

    Args:
        xs: A list of coefficients where xs[i] is the coefficient of x^i.

    Returns:
        A list of coefficients representing the derivative polynomial.
        For xs = [a0, a1, a2, ..., an], the derivative has coefficients
        [a1, 2*a2, 3*a3, ..., n*an].

    pre: len(xs) <= 4
    pre: isinstance(xs, list)
    post: isinstance(__return__, list)
    post: (len(xs) == 0) or (__return__ == [ (i + 1) * xs[i + 1] for i in range(len(xs) - 1) ])
    post: (len(xs) == 0) or (len(__return__) == len(xs) - 1)
    """
    return [(i * xs[i - 1]) for i in range(1, len(xs))]
