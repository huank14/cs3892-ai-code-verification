# Composed by fm/pipeline. contract=deepseek-v2_5_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_5_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_5/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(numbers) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/5 (Zoey): delimiter placed before each element instead of after
from typing import List


def intersperse(numbers: List[int], delimeter: int) -> List[int]:
    """Insert a number 'delimeter' between every two consecutive elements of input list `numbers'.

    pre: len(numbers) <= 4
    pre: isinstance(numbers, list)
    pre: isinstance(delimeter, int)
    pre: all(isinstance(x, int) for x in numbers)
    post: isinstance(__return__, list)
    post: all(isinstance(x, int) for x in __return__)
    post: len(__return__) == max(0, 2 * len(numbers) - 1)
    post: __return__ == [numbers[i // 2] if i % 2 == 0 else delimeter for i in range(max(0, 2 * len(numbers) - 1))]

    >>> intersperse([], 4)
    []
    >>> intersperse([1, 2, 3], 4)
    [1, 4, 2, 4, 3]
    """
    if not numbers:
        return []

    result = []

    for n in numbers[:-1]:
        result.append(delimeter)
        result.append(n)

    result.append(numbers[-1])

    return result
