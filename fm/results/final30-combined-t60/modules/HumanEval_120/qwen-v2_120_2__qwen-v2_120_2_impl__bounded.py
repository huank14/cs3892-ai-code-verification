# Composed by fm/pipeline. contract=qwen-v2_120_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_120_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_120_2.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(arr) <= 4
def maximum(arr: list[int], k: int) -> list[int]:
    """
    Given an array arr of integers and a positive integer k, return a sorted list
    of length k with the maximum k numbers in arr.

    Example 1:
        Input: arr = [-3, -4, 5], k = 3
        Output: [-4, -3, 5]

    Example 2:
        Input: arr = [4, -4, 4], k = 2
        Output: [4, 4]

    Example 3:
        Input: arr = [-3, 2, 1, 2, -1, -2, 1], k = 1
        Output: [2]

    Note:
        1. The length of the array will be in the range of [1, 1000].
        2. The elements in the array will be in the range of [-1000, 1000].
        3. 0 <= k <= len(arr)

    pre: len(arr) <= 4
    pre:
        isinstance(arr, list)
        isinstance(k, int)
        all(isinstance(x, int) for x in arr)
        len(arr) >= 1
        0 <= k <= len(arr)
    post:
        isinstance(__return__, list)
        len(__return__) == k
        __return__ == sorted(__return__)
        all(isinstance(x, int) for x in __return__)
        sorted(arr, reverse=True)[:k] == sorted(__return__, reverse=True)
    """
    # Get the k largest elements, then return them sorted in ascending order
    if k == 0:
        return []
    # Use heapq.nlargest to efficiently find the k largest elements
    import heapq
    largest_k = heapq.nlargest(k, arr)
    return sorted(largest_k)
