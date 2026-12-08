# Composed by fm/pipeline. contract=qwen-v2_5_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_5_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_5/mutants/m5.py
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
    """
    Insert `delimeter` between every two consecutive elements of `numbers`.

    pre: len(numbers) <= 4
    pre: isinstance(numbers, list) and all(isinstance(x, int) for x in numbers) and isinstance(delimeter, int)
    post: isinstance(__return__, list)
    post: len(__return__) == (0 if len(numbers) == 0 else 2 * len(numbers) - 1)
    post: (len(numbers) == 0) or (all(__return__[2 * i] == numbers[i] for i in range(len(numbers))))
    post: (len(numbers) <= 1) or (all(__return__[2 * i + 1] == delimeter for i in range(len(numbers) - 1)))
    """
    if len(numbers) <= 1:
        return []

    result = []

    for n in numbers[:-1]:
        result.append(n)
        result.append(delimeter)

    result.append(numbers[-1])

    return result
