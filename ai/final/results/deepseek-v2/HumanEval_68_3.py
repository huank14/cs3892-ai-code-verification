from typing import List


def _expected_pluck(arr: List[int]) -> List[int]:
    evens = [(value, index) for index, value in enumerate(arr) if value % 2 == 0]
    if not evens:
        return []
    smallest_even = min(value for value, _ in evens)
    for index, value in enumerate(arr):
        if value == smallest_even:
            return [smallest_even, index]
    return []


def pluck(arr: List[int]) -> List[int]:
    """
    Given an array of non-negative integers, return the smallest even value and its smallest index.
    If there are no even values or the array is empty, return [].

    pre: isinstance(arr, list) and all(isinstance(x, int) and x >= 0 for x in arr)
    post: isinstance(__return__, list)
    post: __return__ == _expected_pluck(arr)
    """
    best_value = None
    best_index = -1

    for index, value in enumerate(arr):
        if value % 2 == 0:
            if best_value is None or value < best_value:
                best_value = value
                best_index = index

    if best_value is None:
        return []
    return [best_value, best_index]
