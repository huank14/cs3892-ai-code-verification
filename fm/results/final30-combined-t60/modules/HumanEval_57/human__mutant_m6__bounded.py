# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_57/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_57/mutants/m6.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)
def _spec_monotonic(values) -> bool:
    return (all(a <= b for a, b in zip(values, values[1:]))
            or all(a >= b for a, b in zip(values, values[1:])))
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m6 of HumanEval/57 (Zoey): duplicates removed before comparing (ties rejected)


def monotonic(l: list[int]) -> bool:
    """Recognize weakly increasing and weakly decreasing sequences.

    pre: len(l) <= 4
    pre: isinstance(l, list) and all((_spec_int(x) for x in l))
    post: isinstance(__return__, bool) and __return__ == _spec_monotonic(__old__.l)
    """
    if l == sorted(set(l)) or l == sorted(set(l), reverse=True):
        return True
    return False
