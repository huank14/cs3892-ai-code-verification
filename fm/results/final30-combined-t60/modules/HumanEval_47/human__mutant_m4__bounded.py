# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_47/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_47/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)
def _spec_median(result, values) -> bool:
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return _spec_int(result) and result == ordered[middle]
    if not isinstance(result, float):
        return False
    # Divide two integers so a representable mean survives an oversized sum.
    try:
        midpoint = (ordered[middle - 1] + ordered[middle]) / 2
    except OverflowError:
        return False
    return result == midpoint
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/47 (Zoey): odd length takes the element left of the middle


def median(l: list[int]) -> int | float:
    """Return the middle order statistic or the floating-point midpoint.

    pre: len(l) <= 4
    pre: isinstance(l, list) and len(l) > 0 and all((_spec_int(x) for x in l))
    post: _spec_median(__return__, __old__.l)
    """
    l = sorted(l)
    if len(l) % 2 == 1:
        return l[len(l) // 2 - 1]
    else:
        return (l[len(l) // 2 - 1] + l[len(l) // 2]) / 2.0
