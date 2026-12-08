# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_18/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_18_1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(string) <= 4 and len(substring) <= 2
from typing import Any


def how_many_times(string: str, substring: str) -> int:
    """Count all starting positions, including overlapping matches.

    pre: len(string) <= 4 and len(substring) <= 2
    pre: isinstance(string, str) and isinstance(substring, str) and (len(substring) > 0)
    post: isinstance(__return__, int) and not isinstance(__return__, bool) and __return__ == sum(string[i:i + len(substring)] == substring for i in range(len(string) - len(substring) + 1))
    """
    if substring == "":
        return len(string) + 1
    count = 0
    start = 0
    n = len(string)
    m = len(substring)
    if m == 0:
        return len(string) + 1
    if m > n:
        return 0
    while start <= n - m:
        idx = string.find(substring, start)
        if idx == -1:
            break
        count += 1
        start = idx + 1
    return count