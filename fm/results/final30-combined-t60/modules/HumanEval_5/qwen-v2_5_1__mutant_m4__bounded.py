# Composed by fm/pipeline. contract=qwen-v2_5_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_5_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_5/mutants/m4.py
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
    """
    Insert `delimeter` between every two consecutive elements of the input list `numbers`.

    pre: len(numbers) <= 4
    pre: isinstance(numbers, list) and all(isinstance(x, int) for x in numbers) and isinstance(delimeter, int)
    post: __return__ == ([x for pair in zip(numbers, [delimeter] * (len(numbers) - 1)) for x in pair] if len(numbers) > 1 else list(numbers))
    post: len(__return__) == (2 * len(numbers) - 1 if len(numbers) > 0 else 0)
    post: all(isinstance(x, int) for x in __return__)
    post: (len(__return__) == 0) or (__return__[0] == numbers[0])
    post: (len(__return__) == 0) or (__return__[-1] == numbers[-1])
    post: (len(numbers) == 0) or all(__return__[i] == numbers[i // 2] for i in range(0, len(__return__), 2))
    post: (len(numbers) < 2) or all(__return__[i] == delimeter for i in range(1, len(__return__), 2))
    """
    if not numbers:
        return []

    result = []

    for n in numbers[:-1]:
        result.append(delimeter)
        result.append(n)

    result.append(numbers[-1])

    return result
