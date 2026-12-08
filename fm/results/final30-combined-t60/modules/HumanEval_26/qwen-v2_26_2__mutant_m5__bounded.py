# Composed by fm/pipeline. contract=qwen-v2_26_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_26_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_26/mutants/m5.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(numbers) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/26 (Zoey): only adjacent duplicates removed
from typing import List


def remove_duplicates(numbers: List[int]) -> List[int]:
    """
    From a list of integers, remove all elements that occur more than once.
    Keep order of elements left the same as in the input.

    >>> remove_duplicates([1, 2, 3, 2, 4])
    [1, 3, 4]

    pre: len(numbers) <= 4
    pre: isinstance(numbers, list)
    post: isinstance(__return__, list)
    post: all(isinstance(x, int) for x in __return__)
    post: __return__ == [x for x in numbers if numbers.count(x) == 1]
    post: all(x in numbers for x in __return__)
    post: len(__return__) == len([x for x in numbers if numbers.count(x) == 1])
    post: __return__ == [x for i, x in enumerate(numbers) if numbers.count(x) == 1]
    post: [x for x in __return__ if numbers.count(x) > 1] == []
    post: all(x not in __return__ for x in numbers if numbers.count(x) > 1)
    post: __return__ == [x for x in numbers if numbers.count(x) == 1]
    """
    import collections
    c = collections.Counter(numbers)
    return [n for i, n in enumerate(numbers) if (i == 0 or numbers[i - 1] != n) and (i == len(numbers) - 1 or numbers[i + 1] != n)]
