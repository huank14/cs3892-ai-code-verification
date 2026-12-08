# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_33/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_33/mutants/m1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)
def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)
def _spec_thirds(result, original) -> bool:
    return (_spec_int_list(result)
            and result[::3] == sorted(original[::3])
            and result[1::3] == original[1::3]
            and result[2::3] == original[2::3])
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m1 of HumanEval/33 (Zoey): third-index values sorted in descending order


def sort_third(l: list[int]) -> list[int]:
    """Return a new list with only the multiples-of-three positions sorted.

    pre: len(l) <= 4
    pre: isinstance(l, list) and all((_spec_int(x) for x in l))
    post: __return__ is not l and _spec_thirds(__return__, __old__.l)
    """
    l = list(l)
    l[::3] = sorted(l[::3], reverse=True)
    return l
