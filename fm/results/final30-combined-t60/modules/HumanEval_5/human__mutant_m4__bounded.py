# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_5/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_5/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(numbers) <= 4
# --- contract helpers ---
def _spec_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)
def _spec_int_list(value) -> bool:
    return isinstance(value, list) and all(_spec_int(item) for item in value)
def _spec_interleaving(result, numbers, delimeter) -> bool:
    return (_spec_int_list(result)
            and len(result) == max(0, 2 * len(numbers) - 1)
            and result[::2] == numbers
            and all(value == delimeter for value in result[1::2]))
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/5 (Zoey): delimiter placed before each element instead of after
from typing import List


def intersperse(numbers: list[int], delimeter: int) -> list[int]:
    """Insert one delimiter between consecutive input elements.

    pre: len(numbers) <= 4
    pre: isinstance(numbers, list) and all((_spec_int(x) for x in numbers)) and _spec_int(delimeter)
    post: _spec_interleaving(__return__, __old__.numbers, delimeter)
    """
    if not numbers:
        return []

    result = []

    for n in numbers[:-1]:
        result.append(delimeter)
        result.append(n)

    result.append(numbers[-1])

    return result
