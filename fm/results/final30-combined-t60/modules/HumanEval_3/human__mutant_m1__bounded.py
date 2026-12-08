# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_3/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_3/mutants/m1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(operations) <= 4
# --- contract helpers ---
def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m1 of HumanEval/3 (Zoey): balance of exactly zero counted as below zero (< becomes <=)
from typing import List


def below_zero(operations: list[int]) -> bool:
    """Detect a negative balance at any intermediate prefix.

    pre: len(operations) <= 4
    pre: isinstance(operations, list) and all((_spec_int(x) for x in operations))
    post: isinstance(__return__, bool) and __return__ == any(sum(__old__.operations[:end]) < 0 for end in range(1, len(__old__.operations) + 1))
    """
    balance = 0

    for op in operations:
        balance += op
        if balance <= 0:
            return True

    return False
