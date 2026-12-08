# Composed by fm/pipeline. contract=qwen-v2_9_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_9_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_9/mutants/m3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(numbers) <= 4
# --- contract helpers ---
from typing import List, Tuple
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/9 (Zoey): running maximum starts at 0 instead of the first element
from typing import List, Tuple


def rolling_max(numbers: List[int]) -> List[int]:
    """
    From a given list of integers, generate a list of rolling maximum element
    found until the given moment in the sequence.

    pre: len(numbers) <= 4
    pre: isinstance(numbers, list) and all(isinstance(x, int) for x in numbers)
    post: len(__return__) == len(numbers)
    post: all(isinstance(x, int) for x in __return__)
    post: all(__return__[i] == max(numbers[:i + 1]) for i in range(len(numbers)))
    post: all(numbers[j] <= __return__[i] for i in range(len(numbers)) for j in range(i + 1))
    post: all(__return__[i] >= __return__[i - 1] for i in range(1, len(numbers)))
    post: (__return__ == [1, 2, 3, 3, 3, 4, 4]) if (numbers == [1, 2, 3, 2, 3, 4, 2]) else True
    post: (__return__ == []) if (numbers == []) else True
    """
    running_max = 0
    result = []

    for n in numbers:
        if running_max is None:
            running_max = n
        else:
            running_max = max(running_max, n)

        result.append(running_max)

    return result
