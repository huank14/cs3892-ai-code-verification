from typing import List


def has_close_elements(numbers: List[float], threshold: float) -> bool:
    """Check if in given list of numbers, are any two numbers closer to each other than
    given threshold.

    >>> has_close_elements([1.0, 2.0, 3.0], 0.5)
    False
    >>> has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3)
    True

    pre:
        len(numbers) >= 0
        threshold >= 0
    post:
        all(isinstance(n, (int, float)) for n in numbers)
        isinstance(__return__, bool)
        (len(numbers) < 2) => (__return__ == False)
        (len(numbers) >= 2 and __return__ == True) => (any(abs(numbers[i] - numbers[j]) < threshold for i in range(len(numbers)) for j in range(i + 1, len(numbers))))
        (len(numbers) >= 2 and __return__ == False) => (all(abs(numbers[i] - numbers[j]) >= threshold for i in range(len(numbers)) for j in range(i + 1, len(numbers))))
    """
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if abs(numbers[i] - numbers[j]) < threshold:
                return True
    return False