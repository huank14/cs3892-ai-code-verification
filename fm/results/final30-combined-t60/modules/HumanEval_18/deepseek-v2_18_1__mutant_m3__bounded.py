# Composed by fm/pipeline. contract=deepseek-v2_18_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_18_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_18/mutants/m3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(string) <= 4 and len(substring) <= 2
# --- contract helpers ---
from __future__ import annotations
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/18 (Zoey): stops after the first occurrence


def how_many_times(string: str, substring: str) -> int:
    """Count overlapping occurrences of substring in string.

    pre: len(string) <= 4 and len(substring) <= 2
    pre: isinstance(string, str)
    pre: isinstance(substring, str)
    post: isinstance(__return__, int)
    post: __return__ == (len(string) + 1 if len(substring) == 0 else sum(1 for i in range(len(string) - len(substring) + 1) if string[i:i + len(substring)] == substring))
    """
    times = 0

    for i in range(len(string) - len(substring) + 1):
        if string[i:i+len(substring)] == substring:
            times += 1
            break

    return times
