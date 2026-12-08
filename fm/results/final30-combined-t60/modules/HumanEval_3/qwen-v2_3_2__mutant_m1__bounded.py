# Composed by fm/pipeline. contract=qwen-v2_3_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_3_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_3/mutants/m1.py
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
    """Detect if at any point the bank account balance falls below zero.

    Args:
        operations: A list of integers representing deposit (positive) and
            withdrawal (negative) operations on a bank account that starts
            with a zero balance.

    Returns:
        True if at any point during the application of the operations the
        account balance becomes strictly less than zero; False otherwise.

    Examples:
        >>> below_zero([1, 2, 3])
        False
        >>> below_zero([1, 2, -4, 5])
        True
        >>> below_zero([])
        False
        >>> below_zero([-1])
        True

    pre: len(operations) <= 4
    pre: all(isinstance(op, int) for op in operations)
    post: __return__ is True if any(sum(operations[:i + 1]) < 0 for i in range(len(operations))) else False
    """
    balance = 0

    for op in operations:
        balance += op
        if balance <= 0:
            return True

    return False
