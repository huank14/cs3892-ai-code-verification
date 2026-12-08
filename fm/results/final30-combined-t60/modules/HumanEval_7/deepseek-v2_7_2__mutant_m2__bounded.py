# Composed by fm/pipeline. contract=deepseek-v2_7_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_7_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_7/mutants/m2.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(strings) <= 3 and all(len(s) <= 3 for s in strings) and len(substring) <= 2
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m2 of HumanEval/7 (Zoey): filter inverted (keeps strings without the substring)
from typing import List


def filter_by_substring(strings: List[str], substring: str) -> List[str]:
    """ Filter an input list of strings only for ones that contain given substring

    pre: len(strings) <= 3 and all(len(s) <= 3 for s in strings) and len(substring) <= 2
    pre: isinstance(strings, list)
    pre: all(isinstance(s, str) for s in strings)
    pre: isinstance(substring, str)
    post: isinstance(__return__, list)
    post: all(isinstance(s, str) for s in __return__)
    post: __return__ == [s for s in strings if substring in s]
    post: all(substring in s for s in __return__)
    post: len(__return__) == sum(1 for s in strings if substring in s)

    >>> filter_by_substring([], 'a')
    []
    >>> filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a')
    ['abc', 'bacd', 'array']
    """
    return [x for x in strings if substring not in x]
