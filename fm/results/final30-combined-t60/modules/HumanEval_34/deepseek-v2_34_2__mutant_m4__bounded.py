# Composed by fm/pipeline. contract=deepseek-v2_34_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_34_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_34/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
def _sorted_unique_reference(l: list) -> list:
    ordered = sorted(l)
    result: list = []
    for item in ordered:
        if not result or item != result[-1]:
            result.append(item)
    return result
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/34 (Zoey): repeated values removed entirely


def unique(l: list) -> list:
    """Return sorted unique elements in a list.

    pre: len(l) <= 4
    pre: isinstance(l, list)
    post: isinstance(__return__, list)
    post: __return__ == _sorted_unique_reference(l)

    >>> unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    [0, 2, 3, 5, 9, 123]
    """
    return sorted(x for x in l if l.count(x) == 1)
