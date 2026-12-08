# Composed by fm/pipeline. contract=qwen-v2_18_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_18_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_18/mutants/m3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(string) <= 4 and len(substring) <= 2
# --- contract helpers ---
from typing import Any
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/18 (Zoey): stops after the first occurrence


def how_many_times(string: str, substring: str) -> int:
    """ Find how many times a given substring can be found in the original string. Count overlaping cases.
    >>> how_many_times('', 'a')
    0
    >>> how_many_times('aaa', 'a')
    3
    >>> how_many_times('aaaa', 'aa')
    3

    pre: len(string) <= 4 and len(substring) <= 2
    pre: isinstance(string, str) and isinstance(substring, str)
    post: __return__ >= 0
    post: isinstance(__return__, int)
    post: (substring == "" and __return__ == len(string) + 1) or (substring != "" and sum(1 for i in range(len(string) - len(substring) + 1) if string[i:i + len(substring)] == substring) == __return__)
    """
    times = 0

    for i in range(len(string) - len(substring) + 1):
        if string[i:i+len(substring)] == substring:
            times += 1
            break

    return times
