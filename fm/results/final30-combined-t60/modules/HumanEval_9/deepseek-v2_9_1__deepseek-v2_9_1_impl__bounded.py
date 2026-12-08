# Composed by fm/pipeline. contract=deepseek-v2_9_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_9_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_9_1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(numbers) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
from typing import List


def rolling_max(numbers: List[int]) -> List[int]:
    """Return the rolling maximum of a list of integers.

    >>> rolling_max([1, 2, 3, 2, 3, 4, 2])
    [1, 2, 3, 3, 3, 4, 4]

    pre: len(numbers) <= 4
    pre: isinstance(numbers, list) and all(isinstance(x, int) for x in numbers)
    post: isinstance(__return__, list)
    post: __return__ == [max(numbers[:i + 1]) for i in range(len(numbers))]
    """
    result: List[int] = []
    if not numbers:
        return result

    current_max = numbers[0]
    for number in numbers:
        if number > current_max:
            current_max = number
        result.append(current_max)

    return result
