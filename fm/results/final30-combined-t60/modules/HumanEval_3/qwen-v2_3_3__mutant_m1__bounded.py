# Composed by fm/pipeline. contract=qwen-v2_3_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_3_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_3/mutants/m1.py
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
    """ You're given a list of deposit and withdrawal operations on a bank account that starts with
    zero balance. Your task is to detect if at any point the balance of account fallls below zero, and
    at that point function should return True. Otherwise it should return False.
    >>> below_zero([1, 2, 3])
    False
    >>> below_zero([1, 2, -4, 5])
    True
    pre: len(operations) <= 4
    pre: isinstance(operations, list) and all(isinstance(x, int) for x in operations)
    post: isinstance(__return__, bool)
    post: __return__ == any(sum(operations[:i]) < 0 for i in range(1, len(operations) + 1)) if operations else False
    """
    balance = 0

    for op in operations:
        balance += op
        if balance <= 0:
            return True

    return False
