# Composed by fm/pipeline. contract=qwen-v2_8_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_8_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_8/mutants/m2.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(numbers) <= 4
# --- contract helpers ---
from typing import List, Tuple
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m2 of HumanEval/8 (Zoey): empty product returned as 0
from typing import List, Tuple


def sum_product(numbers: List[int]) -> Tuple[int, int]:
    """For a given list of integers, return a tuple (sum, product) of all elements.

    Empty sum is 0 and empty product is 1.

    pre: len(numbers) <= 4
    pre: isinstance(numbers, list) and all(isinstance(x, int) for x in numbers)
    post: isinstance(__return__, tuple) and len(__return__) == 2
    post: __return__[0] == (sum(numbers) if isinstance(numbers, list) else 0)
    post: __return__[1] == (1 if (isinstance(numbers, list) and len(numbers) == 0) else __import__('functools').reduce(lambda a, b: a * b, numbers, 1))
    post: isinstance(__return__[0], int)
    post: isinstance(__return__[1], int)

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
