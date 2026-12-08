# Composed by fm/pipeline. contract=deepseek-v2_57_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_57_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_57/mutants/m5.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/57 (Zoey): last element ignored


def monotonic(l: list) -> bool:
    """Return True if list elements are monotonically increasing or decreasing.

    >>> monotonic([1, 2, 4, 20])
    True
    >>> monotonic([1, 20, 4, 10])
    False
    >>> monotonic([4, 1, 0, -10])
    True

    pre: len(l) <= 4
    pre: isinstance(l, list)
    post: isinstance(__return__, bool)
    post: __return__ == (all(a <= b for a, b in zip(l, l[1:])) or all(a >= b for a, b in zip(l, l[1:])))
    """
    if l[:-1] == sorted(l[:-1]) or l[:-1] == sorted(l[:-1], reverse=True):
        return True
    return False
