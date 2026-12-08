# Composed by fm/pipeline. contract=deepseek-v2_5_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_5_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_5/mutants/m5.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(numbers) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/5 (Zoey): single-element list returns []
from typing import List


def intersperse(numbers: List[int], delimeter: int) -> List[int]:
    """Insert a number 'delimeter' between every two consecutive elements of input list `numbers`.

    >>> intersperse([], 4)
    []
    >>> intersperse([1, 2, 3], 4)
    [1, 4, 2, 4, 3]

    pre: len(numbers) <= 4
    pre: isinstance(numbers, list) and all(isinstance(x, int) for x in numbers)
    pre: isinstance(delimeter, int)
    post: isinstance(__return__, list)
    post: len(__return__) == (2 * len(numbers) - 1 if numbers else 0)
    post: __return__[::2] == numbers
    post: all(__return__[i] == delimeter for i in range(1, len(__return__), 2))
    """
    if len(numbers) <= 1:
        return []

    result = []

    for n in numbers[:-1]:
        result.append(n)
        result.append(delimeter)

    result.append(numbers[-1])

    return result
