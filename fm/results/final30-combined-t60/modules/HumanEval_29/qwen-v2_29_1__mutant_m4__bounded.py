# Composed by fm/pipeline. contract=qwen-v2_29_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_29_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_29/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(strings) <= 3 and all(len(s) <= 3 for s in strings) and len(prefix) <= 2
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/29 (Zoey): a string equal to the prefix is excluded
from typing import List


def filter_by_prefix(strings: List[str], prefix: str) -> List[str]:
    """Filter an input list of strings only for ones that start with a given prefix.

    >>> filter_by_prefix([], 'a')
    []
    >>> filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a')
    ['abc', 'array']

    pre: len(strings) <= 3 and all(len(s) <= 3 for s in strings) and len(prefix) <= 2
    pre: isinstance(strings, list)
    pre: all(isinstance(s, str) for s in strings)
    pre: isinstance(prefix, str)
    post: isinstance(__return__, list)
    post: all(isinstance(s, str) for s in __return__)
    post: all(s.startswith(prefix) for s in __return__)
    post: all(s in strings for s in __return__)
    post: len(__return__) == len([s for s in strings if s.startswith(prefix)])
    post: __return__ == [s for s in strings if s.startswith(prefix)]
    """
    return [x for x in strings if x.startswith(prefix) and x != prefix]
