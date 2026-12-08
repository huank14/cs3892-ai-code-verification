# Composed by fm/pipeline. contract=qwen-v2_3_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_3_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_3/mutants/m1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(operations) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m1 of HumanEval/3 (Zoey): balance of exactly zero counted as below zero (< becomes <=)
from typing import List


def below_zero(operations: List[int]) -> bool:
    """
    pre: len(operations) <= 4
    pre: all(isinstance(x, int) for x in operations)
    post: __return__ is True or __return__ is False
    post: (not __return__) == (all(sum(operations[:i + 1]) >= 0 for i in range(len(operations))))
    post: __return__ == (not all(sum(operations[:i + 1]) >= 0 for i in range(len(operations))))
    post: (len(operations) == 0) == (__return__ is False)
    post: (len(operations) > 0) and not __return__ == all(sum(operations[:i + 1]) >= 0 for i in range(len(operations)))
    post: (len(operations) > 0) and __return__ == any(sum(operations[:i + 1]) < 0 for i in range(len(operations)))
    """
    balance = 0

    for op in operations:
        balance += op
        if balance <= 0:
            return True

    return False
