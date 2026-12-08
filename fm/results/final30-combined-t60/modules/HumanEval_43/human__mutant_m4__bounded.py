# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_43/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_43/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/43 (Zoey): looks for equal values instead of opposite values


def pairs_sum_to_zero(l: list[int]) -> bool:
    """Decide whether two different positions sum to zero.

    pre: len(l) <= 4
    pre: isinstance(l, list) and all((_spec_int(x) for x in l))
    post: isinstance(__return__, bool) and __return__ == any(-v in __old__.l[i + 1:] for i, v in enumerate(__old__.l))
    """
    for i, l1 in enumerate(l):
        for j in range(i + 1, len(l)):
            if l1 == l[j]:
                return True
    return False
