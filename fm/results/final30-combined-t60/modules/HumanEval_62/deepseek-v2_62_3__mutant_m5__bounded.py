# Composed by fm/pipeline. contract=deepseek-v2_62_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_62_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_62/mutants/m5.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(xs) <= 4
# --- contract helpers ---
from __future__ import annotations
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/62 (Zoey): each exponent multiplied with the previous coefficient


def derivative(xs: list) -> list:
    """Return the derivative of a polynomial represented by coefficients.

    The polynomial is:
        xs[0] + xs[1] * x + xs[2] * x**2 + ...

    pre: len(xs) <= 4
    pre: isinstance(xs, list)
    post: isinstance(__return__, list)
    post: __return__ == [xs[i] * i for i in range(1, len(xs))]
    """
    return [(i * xs[i - 1]) for i in range(1, len(xs))]
