# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_26/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_26/mutants/m5.py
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
# Mutant m5 of HumanEval/26 (Zoey): only adjacent duplicates removed
from typing import List


def remove_duplicates(numbers: list[int]) -> list[int]:
    """Keep the values occurring exactly once, in input order.

    pre: len(numbers) <= 4
    pre: isinstance(numbers, list) and all((_spec_int(x) for x in numbers))
    post: _spec_int_list(__return__) and __return__ == [n for n in __old__.numbers if __old__.numbers.count(n) == 1]
    """
    import collections
    c = collections.Counter(numbers)
    return [n for i, n in enumerate(numbers) if (i == 0 or numbers[i - 1] != n) and (i == len(numbers) - 1 or numbers[i + 1] != n)]
