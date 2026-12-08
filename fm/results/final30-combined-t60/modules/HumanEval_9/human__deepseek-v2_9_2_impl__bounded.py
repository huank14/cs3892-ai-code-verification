# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_9/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_9_2.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(numbers) <= 4
# --- contract helpers ---
def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)
def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)
# --- implementation ---
from typing import List


def rolling_max(numbers: list[int]) -> list[int]:
    """Return the maximum of every nonempty prefix.

    pre: len(numbers) <= 4
    pre: isinstance(numbers, list) and all((_spec_int(x) for x in numbers))
    post: _spec_int_list(__return__) and __return__ == [max(__old__.numbers[:end]) for end in range(1, len(__old__.numbers) + 1)]
    """
    result: List[int] = []
    if not numbers:
        return result

    current_max: int = numbers[0]
    result.append(current_max)

    for number in numbers[1:]:
        if number > current_max:
            current_max = number
        result.append(current_max)

    return result
