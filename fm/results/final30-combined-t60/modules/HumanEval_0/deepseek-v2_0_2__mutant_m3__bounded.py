# Composed by fm/pipeline. contract=deepseek-v2_0_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_0_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_0/mutants/m3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(numbers) <= 3
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/0 (Zoey): only compares neighbours in original (unsorted) order
from typing import List


def has_close_elements(numbers: List[float], threshold: float) -> bool:
    """Check if any two numbers in numbers are closer than threshold.

    pre: len(numbers) <= 3
    pre: isinstance(numbers, list) and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in numbers)
    pre: isinstance(threshold, (int, float)) and not isinstance(threshold, bool)
    post: isinstance(__return__, bool)
    post: __return__ == any(abs(numbers[i] - numbers[j]) < threshold for i in range(len(numbers)) for j in range(i + 1, len(numbers)))

    >>> has_close_elements([1.0, 2.0, 3.0], 0.5)
    False
    >>> has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3)
    True
    """
    for idx in range(len(numbers) - 1):
        distance = abs(numbers[idx] - numbers[idx + 1])
        if distance < threshold:
            return True

    return False
