# Composed by fm/pipeline. contract=qwen-v2_5_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_5_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_5/mutants/m4.py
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
    Insert a number 'delimeter' between every two consecutive elements of input list `numbers`.

    pre: len(numbers) <= 4
    pre:
        isinstance(numbers, list)
        all(isinstance(x, int) for x in numbers)
        isinstance(delimeter, int)
    post:
        isinstance(__return__, list)
        all(isinstance(x, int) for x in __return__)
        (len(numbers) == 0) == (len(__return__) == 0)
        (len(__return__) == (len(numbers) * 2 - 1)) if (len(numbers) > 0) else (len(__return__) == 0)
        all(__return__[2 * i] == numbers[i] for i in range(len(numbers))) if (len(numbers) > 0) else True
        all(__return__[2 * i + 1] == delimeter for i in range(len(numbers) - 1)) if (len(numbers) > 1) else True
    """
    if not numbers:
        return []

    result = []

    for n in numbers[:-1]:
        result.append(delimeter)
        result.append(n)

    result.append(numbers[-1])

    return result
