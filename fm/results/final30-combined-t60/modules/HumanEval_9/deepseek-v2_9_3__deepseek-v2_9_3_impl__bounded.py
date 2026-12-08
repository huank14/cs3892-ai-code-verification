# Composed by fm/pipeline. contract=deepseek-v2_9_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_9_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_9_3.py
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
    pre: isinstance(numbers, list) and all(isinstance(x, int) for x in numbers)
    post: __return__ == [max(numbers[:i + 1]) for i in range(len(numbers))]
    """
    if not numbers:
        return []

    result: List[int] = []
    current_max = numbers[0]

    for value in numbers:
        if value > current_max:
            current_max = value
        result.append(current_max)

    return result
