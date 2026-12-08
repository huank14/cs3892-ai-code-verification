# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_9/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_9/mutants/m3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(numbers) <= 4
# --- contract helpers ---
def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)
def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/9 (Zoey): running maximum starts at 0 instead of the first element
from typing import List, Tuple


def rolling_max(numbers: list[int]) -> list[int]:
    """Return the maximum of every nonempty prefix.

    pre: len(numbers) <= 4
    pre: isinstance(numbers, list) and all((_spec_int(x) for x in numbers))
    post: _spec_int_list(__return__) and __return__ == [max(__old__.numbers[:end]) for end in range(1, len(__old__.numbers) + 1)]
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
