# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_90/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_90/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(lst) <= 4
# --- contract helpers ---
def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)
def _spec_second(result, values) -> bool:
    if result is None:
        return len(set(values)) < 2
    return (_spec_int(result) and result in values
            and len({v for v in values if v < result}) == 1)
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/90 (Zoey): single distinct value not handled (< 2 becomes < 1)

def next_smallest(lst: list[int]) -> int | None:
    """Return the second distinct smallest value when it exists.

    pre: len(lst) <= 4
    pre: isinstance(lst, list) and all((_spec_int(x) for x in lst))
    post: _spec_second(__return__, __old__.lst)
    """
    lst = sorted(set(lst))
    return None if len(lst) < 1 else lst[1]
