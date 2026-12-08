# Composed by fm/pipeline. contract=deepseek-v2_40_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_40_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_40_2.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
from typing import List


def triples_sum_to_zero(l: List[int]) -> bool:
    """
    Return True if there are three distinct indices in ``l`` whose values sum to zero.

    pre: len(l) <= 4
    pre: isinstance(l, list)
    pre: all(isinstance(x, int) for x in l)
    post: isinstance(__return__, bool)
    post: __return__ == any(l[i] + l[j] + l[k] == 0 for i in range(len(l)) for j in range(i + 1, len(l)) for k in range(j + 1, len(l)))

    >>> triples_sum_to_zero([1, 3, 5, 0])
    False
    >>> triples_sum_to_zero([1, 3, -2, 1])
    True
    >>> triples_sum_to_zero([1, 2, 3, 7])
    False
    >>> triples_sum_to_zero([2, 4, -5, 3, 9, 7])
    True
    >>> triples_sum_to_zero([1])
    False
    """
    nums = sorted(l)
    n = len(nums)

    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        left = i + 1
        right = n - 1

        while left < right:
            total = nums[i] + nums[left] + nums[right]

            if total == 0:
                return True
            elif total < 0:
                left += 1
            else:
                right -= 1

    return False
