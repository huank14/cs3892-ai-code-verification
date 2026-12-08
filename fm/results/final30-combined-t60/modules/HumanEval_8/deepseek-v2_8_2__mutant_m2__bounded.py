# Composed by fm/pipeline. contract=deepseek-v2_8_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_8_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_8/mutants/m2.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(numbers) <= 4
# --- contract helpers ---
import functools
import operator
from typing import List, Tuple
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m2 of HumanEval/8 (Zoey): empty product returned as 0
from typing import List, Tuple


def sum_product(numbers: List[int]) -> Tuple[int, int]:
    """For a given list of integers, return a tuple consisting of a sum and a product of all the integers in a list.
    Empty sum should be equal to 0 and empty product should be equal to 1.

    pre: len(numbers) <= 4
    pre: isinstance(numbers, list) and all(isinstance(x, int) for x in numbers)
    post: isinstance(__return__, tuple) and len(__return__) == 2
    post: __return__[0] == sum(numbers)
    post: __return__[1] == functools.reduce(operator.mul, numbers, 1)

    >>> sum_product([])
    (0, 1)
    >>> sum_product([1, 2, 3, 4])
    (10, 24)
    """
    if not numbers:
        return 0, 0
    sum_value = 0
    prod_value = 1

    for n in numbers:
        sum_value += n
        prod_value *= n
    return sum_value, prod_value
