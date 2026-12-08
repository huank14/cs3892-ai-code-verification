# Composed by fm/pipeline. contract=deepseek-v2_62_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_62_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_62/mutants/m5.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(xs) <= 4
# --- contract helpers ---
from typing import Any, List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/62 (Zoey): each exponent multiplied with the previous coefficient


def derivative(xs: List[Any]) -> List[Any]:
    """Return the derivative of the polynomial represented by coefficients xs.

    The polynomial is xs[0] + xs[1] * x + xs[2] * x^2 + ...
    The result is returned as coefficients in the same form.

    pre: len(xs) <= 4
    pre: isinstance(xs, list)
    post: __return__ == [i * xs[i] for i in range(1, len(xs))]
    post: all(__return__[i] == (i + 1) * xs[i + 1] for i in range(len(xs) - 1))
    """
    return [(i * xs[i - 1]) for i in range(1, len(xs))]
