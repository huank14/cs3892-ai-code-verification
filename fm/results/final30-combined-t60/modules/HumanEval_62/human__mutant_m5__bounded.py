# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_62/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_62/mutants/m5.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(xs) <= 4
# --- contract helpers ---
def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)
def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/62 (Zoey): each exponent multiplied with the previous coefficient


def derivative(xs: list[int]) -> list[int]:
    """Return derivative coefficients in ascending degree order.

    pre: len(xs) <= 4
    pre: isinstance(xs, list) and all((_spec_int(x) for x in xs))
    post: _spec_int_list(__return__) and len(__return__) == max(0, len(__old__.xs) - 1) and all(value == (j + 1) * __old__.xs[j + 1] for j, value in enumerate(__return__))
    """
    return [(i * xs[i - 1]) for i in range(1, len(xs))]
