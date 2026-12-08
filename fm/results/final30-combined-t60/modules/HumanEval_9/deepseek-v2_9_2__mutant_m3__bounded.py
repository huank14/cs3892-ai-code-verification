# Composed by fm/pipeline. contract=deepseek-v2_9_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_9_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_9/mutants/m3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(numbers) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/9 (Zoey): running maximum starts at 0 instead of the first element
from typing import List, Tuple


def rolling_max(numbers: List[int]) -> List[int]:
    """Return the rolling maximum of a list of integers.

    pre: len(numbers) <= 4
    pre: isinstance(numbers, list)
    pre: all(isinstance(x, int) for x in numbers)
    post: isinstance(__return__, list)
    post: len(__return__) == len(numbers)
    post: all(__return__[i] == max(numbers[:i + 1]) for i in range(len(numbers)))
    post: all(isinstance(y, int) for y in __return__)

    >>> rolling_max([1, 2, 3, 2, 3, 4, 2])
    [1, 2, 3, 3, 3, 4, 4]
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
