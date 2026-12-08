# Composed by fm/pipeline. contract=qwen-v2_9_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_9_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_9_1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(numbers) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
from typing import List


def rolling_max(numbers: List[int]) -> List[int]:
    """From a given list of integers, generate a list of rolling maximum element found until given moment
    in the sequence.

    >>> rolling_max([1, 2, 3, 2, 3, 4, 2])
    [1, 2, 3, 3, 3, 4, 4]

    pre: len(numbers) <= 4
    pre: isinstance(numbers, list)
    pre: all(isinstance(x, int) for x in numbers)
    post: isinstance(__return__, list)
    post: len(__return__) == len(numbers)
    post: all(__return__[i] == max(numbers[0:i+1]) for i in range(len(numbers)))
    """
    result: List[int] = []
    current_max = None
    for num in numbers:
        if current_max is None or num > current_max:
            current_max = num
        result.append(current_max)
    return result
