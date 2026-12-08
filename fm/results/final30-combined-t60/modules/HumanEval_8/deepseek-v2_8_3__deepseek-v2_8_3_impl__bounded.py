# Composed by fm/pipeline. contract=deepseek-v2_8_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_8_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_8_3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(numbers) <= 4
# --- contract helpers ---
from typing import List, Tuple
import math
# --- implementation ---
from typing import List, Tuple
import math


def sum_product(numbers: List[int]) -> Tuple[int, int]:
    """Return the sum and product of a list of integers.

    pre: len(numbers) <= 4
    pre: isinstance(numbers, list) and all(isinstance(n, int) for n in numbers)
    post: isinstance(__return__, tuple) and len(__return__) == 2
    post: __return__[0] == sum(numbers)
    post: __return__[1] == math.prod(numbers)

    >>> sum_product([])
    (0, 1)
    >>> sum_product([1, 2, 3, 4])
    (10, 24)
    """
    return sum(numbers), math.prod(numbers)
