# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_7/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_7/mutants/m2.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(strings) <= 3 and all(len(s) <= 3 for s in strings) and len(substring) <= 2
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m2 of HumanEval/7 (Zoey): filter inverted (keeps strings without the substring)
from typing import List


def filter_by_substring(strings: list[str], substring: str) -> list[str]:
    """Keep each input string containing the case-sensitive substring.

    pre: len(strings) <= 3 and all(len(s) <= 3 for s in strings) and len(substring) <= 2
    pre: isinstance(strings, list) and all((isinstance(s, str) for s in strings)) and isinstance(substring, str)
    post: isinstance(__return__, list) and all(isinstance(s, str) for s in __return__) and __return__ == [s for s in __old__.strings if substring in s]
    """
    return [x for x in strings if substring not in x]
